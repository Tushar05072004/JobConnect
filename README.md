# JobConnect – AWS Cloud Deployment of a Flask Job Portal

A Python Flask-based Job Portal deployed on Amazon Web Services (AWS) using a multi-tier cloud architecture. The application uses Amazon EC2, Amazon RDS for MySQL, an Application Load Balancer, an Auto Scaling Group, Amazon S3 and AWS Systems Manager Parameter Store.

## Project Overview

JobConnect is a web-based job portal that displays job opportunities stored in a MySQL database. The application is built using Python Flask and deployed on AWS to demonstrate cloud infrastructure configuration, application deployment, database connectivity, load balancing and automated instance management.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Database | MySQL |
| Web Server | Nginx |
| Application Server | Gunicorn |
| Cloud Platform | Amazon Web Services |
| Compute | Amazon EC2 |
| Database Hosting | Amazon RDS |
| Load Balancing | Application Load Balancer |
| Scaling | Auto Scaling Group |
| Object Storage | Amazon S3 |
| Secret Management | AWS Systems Manager Parameter Store |
| Source Code | GitHub |

## AWS Architecture

The project is deployed in the AWS Mumbai Region (`ap-south-1`).

![JobConnect AWS Architecture](docs/architecture/jobconnect-aws-architecture.png)

### Architecture Components

1. **Amazon VPC:** Custom VPC with CIDR `10.0.0.0/16`.
2. **Subnets:** Six public and private subnets distributed across two Availability Zones.
3. **Internet Gateway:** Provides internet connectivity to public subnets.
4. **Application Load Balancer:** Distributes incoming HTTP requests to healthy application instances.
5. **Amazon EC2:** Hosts the Flask application using Gunicorn and Nginx.
6. **Auto Scaling Group:** Manages EC2 application instance capacity.
7. **Amazon RDS:** Hosts the MySQL database in private database subnets.
8. **Amazon S3:** Stores database backup files.
9. **AWS IAM:** Provides permissions to EC2 instances.
10. **Systems Manager Parameter Store:** Stores the database password as a SecureString parameter.

## VPC and Network Configuration

**VPC Name:** `JobConnect-VPC`  
**CIDR:** `10.0.0.0/16`  
**Region:** `ap-south-1`

| Subnet | CIDR | Availability Zone | Purpose |
|---|---|---|---|
| Public-Subnet-1 | 10.0.1.0/24 | ap-south-1a | ALB and EC2 |
| Private-App-Subnet-1 | 10.0.2.0/24 | ap-south-1a | Reserved application subnet |
| Private-DB-Subnet-1 | 10.0.3.0/24 | ap-south-1a | RDS |
| Public-Subnet-2 | 10.0.4.0/24 | ap-south-1b | ALB and EC2 |
| Private-App-Subnet-2 | 10.0.5.0/24 | ap-south-1b | Reserved application subnet |
| Private-DB-Subnet-2 | 10.0.6.0/24 | ap-south-1b | RDS |

## Application Request Flow

1. Users access the JobConnect website through the Application Load Balancer DNS name.
2. The ALB forwards incoming HTTP requests to a healthy EC2 target.
3. Nginx receives traffic on port 80 and forwards requests to Gunicorn on port 5000.
4. Gunicorn runs the Flask application.
5. Flask communicates with Amazon RDS MySQL on port 3306.
6. MySQL returns job records to the Flask application.
7. The application displays job listings in the user's browser.

## Database Configuration

- Database engine: MySQL
- Database name: `jobconnect`
- Database user: `admin`
- Database port: `3306`
- Hosting: Amazon RDS
- Accessibility: Private

Database credentials are stored using AWS Systems Manager Parameter Store. The password is not included in the GitHub repository.

## Load Balancing and Auto Scaling

**Load Balancer:** `JobConnect-ALB`  
**Target Group:** `JobConnect-TG`  
**Auto Scaling Group:** `JobConnect-ASG`  
**Launch Template:** `JobConnect-LT`

| Setting | Value |
|---|---:|
| Desired capacity | 1 |
| Minimum capacity | 1 |
| Maximum capacity | 2 |

The Auto Scaling Group manages the EC2 application instances and integrates with the target group for health checks.

## Amazon S3 Database Backup

**Bucket:** `jobconnect-assets-5076`

The MySQL database was backed up using `mysqldump` and uploaded to Amazon S3.

Backup object:

`database-backups/jobconnect_backup.sql`

The S3 bucket is configured with Block Public Access enabled. Database backup files are kept outside this public GitHub repository.

## Security Configuration

- Security Groups restrict communication between AWS resources.
- The RDS database is not publicly accessible.
- MySQL port 3306 is permitted from the application EC2 security group.
- EC2 access through SSH is restricted to the authorized IP address.
- Database password is stored as a SecureString in Parameter Store.
- EC2 uses an IAM role to access the required AWS services.
- S3 Block Public Access is enabled.

## Deployment Evidence

Screenshots of the AWS configuration and deployment are available in the following folders:

- [VPC and Networking Screenshots](docs/screenshots/)
- [EC2 and IAM Screenshots](docs/screenshots/)
- [RDS Database Screenshots](docs/screenshots/)
- [Load Balancer Screenshots](docs/screenshots/)
- [Auto Scaling Screenshots](docs/screenshots/)
- [S3 and Systems Manager Screenshots](docs/screenshots/)

### Architecture Diagram

[View JobConnect AWS Architecture](docs/architecture/jobconnect-aws-architecture.png)

## Project Limitations and Design Decisions

- The Auto Scaling Group currently uses public subnets because NAT Gateway and VPC endpoints were excluded from this cost-conscious deployment.
- Private application subnets were created but are not currently used by the Auto Scaling Group.
- RDS remains in private database subnets.
- S3 is used for database backup storage; direct application file uploads to S3 are not implemented.
- CloudTrail, EFS, NAT Gateway and CloudWatch alarms were not included in this deployment.
- A CPU-based scaling policy is not documented as configured unless separately created and verified.

## Learning Outcomes

Through this project, I gained hands-on experience with:

- AWS VPC and subnet configuration.
- Internet Gateway and route table configuration.
- EC2 instance provisioning and application deployment.
- IAM roles and security groups.
- Amazon RDS MySQL connectivity.
- Nginx and Gunicorn configuration.
- Application Load Balancer configuration.
- Auto Scaling Group setup.
- Amazon S3 database backups.
- AWS Systems Manager Parameter Store.
- Cloud-based application troubleshooting.

## Author

**Tushar Suryawanshi**

GitHub: [Tushar05072004](https://github.com/Tushar05072004)

---

*This project was developed for hands-on learning and demonstration of AWS cloud deployment concepts.*
