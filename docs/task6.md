# Task 6: CI/CD Pipeline

## Time spent
2 hours 30 minutes on CI/CD pipeline setup, AWS role creation, deployment, troubleshooting, and verification  
1 hour on documentation  
Total: **3 hours 30 minutes**

## Technology used
I used GitHub Actions for deployment, Amazon S3 for storage, GitHub OIDC for authentication to AWS, PostgreSQL, and Docker.

## IAM roles and permissions
Created an IAM role for the SSM agent to configure, update, and manage resources remotely.  
This role gave the EC2 instance an identity and permissions to communicate with AWS Systems Manager.  
![IAM role for the SSM agent](images/task6-01.png)

Attached the role to the EC2 instance.  
![SSM role attached to the EC2 instance](images/task6-02.png)

Then I created an IAM role for GitHub to authenticate to AWS using OIDC.  
![IAM role for GitHub OIDC authentication](images/task6-03.png)

After that, I created a policy for GitHub Actions to allow the workflow to upload Docker image artifacts to the S3 bucket and send a deployment command to the EC2 instance, and attached it to the role.  
![Policy allowing GitHub Actions to upload to S3 and send commands to EC2](images/task6-04.png)

Then I connected the GitHub repository to AWS by adding variables.  
![GitHub repository variables for AWS](images/task6-05.png)

## Testing GitHub OIDC authentication
Then I tested GitHub OIDC authentication to AWS.

The pipeline failed due to a mismatch between the GitHub `sub` claim and the subject condition in the AWS role's trust policy.  
![Pipeline failure caused by trust policy subject mismatch](images/task6-06.png)

I updated the IAM role trust policy and reran the pipeline, which authenticated successfully.  
![Successful OIDC authentication after updating the trust policy](images/task6-07.png)

## Preparing the EC2 instance
Then I created a dedicated directory for the application and its database initialization script.

I also gave `ec2-user` ownership so the deployment commands can manage the files without running everything as root.  
![Application directory created with ec2-user ownership](images/task6-08.png)

I downloaded Docker Compose on the instance to define both the PostgreSQL and Flask app containers in one config file and manage them together.

I stored the database credentials on the EC2 instance in a `.env.compose` file and restricted access to the file so that only my instance can read/modify it when Docker Compose reads the credentials.

Then I created the compose file on the EC2 instance.

I created an SQL script to ensure PostgreSQL creates the table that the Flask app uses when the database is initialized for the first time.

Docker Compose mounts the SQL file into the PostgreSQL init directory, and PostgreSQL executes it when creating a new database data directory.

Added role permissions to allow the EC2 instance to download artifacts from the S3 bucket.  
![EC2 role permissions for downloading artifacts from S3 (part 1)](images/task6-09.png)  
![EC2 role permissions for downloading artifacts from S3 (part 2)](images/task6-10.png)

## Pipeline
Then I created `deploy.yml`, which checks out my repository, installs Python dependencies and runs available tests, builds the Docker image, packages the image and deployment config, authenticates to AWS, uploads artifacts to the S3 bucket, and eventually triggers the deployment on the EC2 instance using SSM.

The pipeline is set to trigger on push.  
![deploy.yml workflow](images/task6-11.png)

## Verification
Verified the S3 bucket had the uploaded artifacts.  
![Artifacts uploaded to the S3 bucket](images/task6-12.png)

Verified the EC2 instance downloaded the artifacts and the Docker image.  
![Artifacts and Docker image downloaded on the EC2 instance](images/task6-13.png)

Then I added the automated application tests to the pipeline to verify the application before building and deploying to the EC2 instance.

The tests I ran include: health check, list, create, get, update, delete tasks, missing title, invalid status, and non-existent tasks.  
![Automated application tests in the pipeline](images/task6-14.png)

Confirmed the application health; this shows the app is up and connected to the database.  
![Application health check response](images/task6-15.png)

Confirmed the tasks; the `[]` shows they are stored in the database.  
![Tasks endpoint returning an empty list from the database](images/task6-16.png)

## Challenges faced

- GitHub OIDC `sub` claim did not match the subject condition in the IAM role's trust policy
