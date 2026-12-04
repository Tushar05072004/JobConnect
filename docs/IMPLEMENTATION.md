# JobConnect – AWS Deployment Implementation

This document describes the implementation and deployment of the JobConnect Flask application on Amazon Web Services (AWS).

## 1. AWS Region and Project Configuration

| Configuration | Value |
|---|---|
| Project | JobConnect |
| Cloud Provider | Amazon Web Services |
| Region | Asia Pacific (Mumbai) – ap-south-1 |
| VPC | JobConnect-VPC |
| VPC CIDR | 10.0.0.0/16 |
| Application | Python Flask |
| Database | Amazon RDS MySQL |

## 2. VPC Creation

Created a custom VPC named `JobConnect-VPC`.

- IPv4 CIDR: `10.0.0.0/16`
- Region: `ap-south-1`

Created six subnets across two Availability Zones:

- Two public subnets.
- Two private application subnets.
- Two private database subnets.

Refer to the screenshots in `docs/screenshots/` for the VPC and subnet configuration.

## 3. Internet Gateway and Route Tables

Created and attached `JobConnect-IGW` to the VPC.

Configured the public route table:

- Destination: `10.0.0.0/16` – Local
- Destination: `0.0.0.0/0` – Internet Gateway

Configured the private route table:

- Destination: `10.0.0.0/16` – Local

NAT Gateway was intentionally excluded to reduce deployment costs.

## 4. Security Groups

Created separate security groups for the application, database and load balancer.

| Security Group | Inbound Configuration |
|---|---|
| JobConnect-ALB-SG | HTTP 80 from internet |
| JobConnect-Web-SG | HTTP 80 from ALB security group; SSH 22 restricted to authorized IP |
| JobConnect-DB-SG | MySQL 3306 from application security group |

These rules restrict communication between the application and database tiers.

## 5. IAM Role Configuration

Created an EC2 IAM role named `JobConnect-EC2-Role`.

Attached permissions for:

- AmazonSSMManagedInstanceCore
- Reading the required database password parameter from Systems Manager Parameter Store.
- KMS decryption permission required for the SecureString parameter, where applicable.

The EC2 instance uses this role to access the required AWS resources without storing AWS access keys in the application.

## 6. Amazon RDS MySQL Setup

Created an Amazon RDS MySQL database.

Configuration:

| Setting | Value |
|---|---|
| Database name | jobconnect |
| Database username | admin |
| Database engine | MySQL |
| Port | 3306 |
| Connectivity | Private |
| DB subnet group | jobconnect-db-subnet-group |

The RDS database is placed in private database subnets.

The application connects to RDS using environment variables:

- `DB_HOST`
- `DB_USER`
- `DB_PASSWORD`
- `DB_NAME`

The database password is not stored in this repository.

## 7. EC2 Application Deployment

Provisioned an Amazon Linux 2023 EC2 instance using the `JobConnect-Web-Server` configuration.

Installed the required software:

- Python 3
- Git
- Python dependencies
- Gunicorn
- Nginx

Cloned the JobConnect application source code from GitHub.

Installed the application dependencies using `requirements.txt`.

Configured the environment variables in `/etc/jobconnect.env`.

## 8. Flask, Gunicorn and Nginx Configuration

The Flask application runs through Gunicorn.

Nginx acts as a reverse proxy.

Application request flow:

Browser → Nginx (Port 80) → Gunicorn (Port 5000) → Flask → RDS MySQL

Configured a systemd service named `jobconnect.service` to manage the Gunicorn application process.

Nginx was configured to forward incoming HTTP requests to the Gunicorn application.

## 9. AWS Systems Manager Parameter Store

Created a SecureString parameter:

`/jobconnect/prod/DB_PASSWORD`

The EC2 IAM role has permission to retrieve the required parameter.

The application uses the retrieved database password through its environment configuration.

The actual password must never be committed to GitHub.

## 10. Application Load Balancer

Created an internet-facing Application Load Balancer.

| Configuration | Value |
|---|---|
| Name | JobConnect-ALB |
| Scheme | Internet-facing |
| Listener | HTTP 80 |
| Target Group | JobConnect-TG |
| Target Type | Instances |
| Health Check Path | `/` |

The load balancer forwards incoming requests to healthy application instances.

## 11. Launch Template and Auto Scaling Group

Created a launch template named `JobConnect-LT`.

Created the Auto Scaling Group named `JobConnect-ASG`.

| Configuration | Value |
|---|---:|
| Desired Capacity | 1 |
| Minimum Capacity | 1 |
| Maximum Capacity | 2 |
| Health Checks | EC2 and ELB |
| Health Check Grace Period | 300 seconds |

The Auto Scaling Group uses the public application subnets in two Availability Zones.

The launch template provides the configuration used when launching managed EC2 instances.

## 12. Amazon S3 Database Backup

Created the S3 bucket:

`jobconnect-assets-5076`

Configured the bucket with:

- Block Public Access enabled.
- Server-side encryption using SSE-S3.
- Private object access.

Created a MySQL database backup using `mysqldump` and uploaded it to:

`database-backups/jobconnect_backup.sql`

The database backup is stored in S3 and is not included in this GitHub repository.

## 13. Application Testing

Performed the following deployment checks:

- Verified that the EC2 instance was running.
- Verified the Gunicorn and Nginx services.
- Tested the Flask application.
- Verified the RDS MySQL connection.
- Checked the Application Load Balancer target health.
- Accessed the website through the ALB DNS name.
- Verified that job listings were displayed.

## 14. Important Architecture Decisions

The deployment uses public subnets for the Auto Scaling Group because NAT Gateway and VPC endpoints were excluded from this cost-conscious implementation.

The RDS database remains in private subnets.

Private application subnets were created but are not currently used by the Auto Scaling Group.

CloudTrail, EFS, NAT Gateway and CloudWatch alarms were not configured as part of this project.

## 15. Conclusion

JobConnect demonstrates the deployment of a Python Flask application on AWS using EC2, RDS MySQL, an Application Load Balancer, an Auto Scaling Group, S3, IAM and Systems Manager Parameter Store.

The project provided practical experience in AWS networking, infrastructure configuration, application deployment, database connectivity, security and cloud troubleshooting.
