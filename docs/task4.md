# Task 4: Cloud Storage (Amazon S3)

## Time spent
30 minutes on Amazon S3 configuration, 30 minutes on documentation  
Total: **1 hour**

## Cloud technology used
I used an Amazon S3 bucket.  
I configured my local PowerShell with AWS credentials.

Using an IAM user, I created the S3 bucket using the AWS Console.  
![Created the S3 bucket](images/task4-01.png)

I disabled public access on the S3 bucket to make it private.  
![Blocked public access on the S3 bucket](images/task4-02.png)

Then I created a sample file and uploaded it to the S3 bucket.  
![Uploaded the sample file to the S3 bucket](images/task4-03.png)

After uploading, I retrieved it using CLI commands (`aws s3 cp` command).  
![Retrieved the file using aws s3 cp](images/task4-04.png)

After successfully retrieving the file, I compared their hashes.  
![Compared the hashes of the original and retrieved files](images/task4-05.png)
