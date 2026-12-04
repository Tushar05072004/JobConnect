# JobConnect – Troubleshooting Guide

This document covers common issues that may occur while deploying and running the JobConnect Flask application on AWS.

## 1. EC2 Cannot Connect to RDS

**Possible causes:**
- Incorrect RDS endpoint.
- Incorrect database security group rules.
- Incorrect database port.
- Network configuration problems.

**Solutions:**
1. Verify the RDS endpoint in the AWS RDS console.
2. Confirm that the RDS security group allows inbound MySQL traffic on port `3306` from `JobConnect-Web-SG`.
3. Confirm that the application uses the correct database endpoint.
4. Verify that the RDS instance is available.

## 2. Invalid Database Credentials

**Possible causes:**
- Incorrect database username or password.
- Missing environment variables.
- Incorrect Systems Manager Parameter Store configuration.

**Solutions:**
1. Verify the database username and database name.
2. Confirm that the EC2 IAM role has permission to retrieve the required SSM parameter.
3. Check that the parameter `/jobconnect/prod/DB_PASSWORD` exists.
4. Verify that the application environment variables use the correct names:
   - `DB_HOST`
   - `DB_USER`
   - `DB_PASSWORD`
   - `DB_NAME`

Never expose database passwords in screenshots, GitHub files, or public documentation.

## 3. Website Shows 502 Bad Gateway

**Possible causes:**
- Gunicorn is not running.
- Flask application has stopped.
- Nginx cannot reach the Gunicorn service.
- Incorrect application port configuration.

**Solutions:**
1. Check the status of the `jobconnect.service` systemd service.
2. Verify that Gunicorn is configured to listen on `127.0.0.1:5000`.
3. Confirm that Nginx forwards requests to the correct Gunicorn address.
4. Review application and Nginx logs for errors.

## 4. ALB Target Shows Unhealthy

**Possible causes:**
- Incorrect target group port.
- Incorrect health check path.
- EC2 security group does not allow traffic from the ALB.
- Application or Nginx is not responding.

**Solutions:**
1. Verify that the target group uses HTTP port `80`.
2. Confirm that the health check path is `/`.
3. Check that `JobConnect-Web-SG` allows inbound HTTP traffic from `JobConnect-ALB-SG`.
4. Verify that the application responds successfully through Nginx.
5. Review the target group's health status and reason.

## 5. Auto Scaling Instance Does Not Start the Application

**Possible causes:**
- Incorrect launch template configuration.
- Incorrect user data.
- Missing IAM permissions.
- Application installation or startup failure.

**Solutions:**
1. Verify that the Auto Scaling group uses the correct launch template version.
2. Review the EC2 instance system logs and user-data execution logs.
3. Check the EC2 IAM role permissions.
4. Verify that the instance can access the required installation resources.
5. Confirm that the application service starts successfully.

## 6. S3 Database Backup Upload Fails

**Possible causes:**
- Incorrect S3 bucket name.
- Incorrect AWS region.
- Missing IAM permissions.
- Incorrect bucket configuration.

**Solutions:**
1. Verify the bucket name: `jobconnect-assets-5076`.
2. Confirm that the bucket is in `ap-south-1`.
3. Check that the EC2 IAM identity has the required S3 permissions.
4. Verify that the backup upload operation completed successfully.

Keep the S3 bucket private. Do not upload database backups to the public GitHub repository.

## 7. Security and Configuration Best Practices

- Never commit database passwords or AWS access keys.
- Store sensitive configuration in AWS Systems Manager Parameter Store.
- Use IAM roles instead of hardcoding AWS credentials.
- Allow database access only from the application security group.
- Keep RDS private.
- Keep S3 Block Public Access enabled.
- Avoid uploading `.env`, `jobconnect.env`, private keys, or SQL database backups to GitHub.

## Conclusion

This guide provides basic troubleshooting steps for the JobConnect AWS deployment. When an issue occurs, check the relevant AWS service configuration, security groups, application logs, and IAM permissions before making changes.
