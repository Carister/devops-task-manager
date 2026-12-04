**TASK 3**

**Time spent:**   
2 hours on AWS setup, EC2 instance configuration, and troubleshooting cloud-init script failure. 30 mins on documentation  
Total \= 2hours 30mins

**Cloud technology used:**  
I chose AWS and used us-east-1 as the region

**Setup:**  
First, I created a key pair for secure authentication when connecting to the Linux server using SSH.

![Task 3 screenshot 1](images/task3-01.png)

Then created a dedicated SSH directory on my machine and saved the downloaded key  
I restricted access to the private key to remove inherited permissions and grant my machine user read access. 

Before creating the VM, I configured the security group.   
In the inbound rules, I opened port 22 for SSH and port 80 for HTTP

![Task 3 screenshot 2](images/task3-02.png)

**EC2 Instance**  
Proceed to launch the EC2 instance.  
I used Amazon Linux as the AMI and t3.micro as the instance type. I selected the key pair and security group I had created. 

Then I configured the user data script to automate the server setup and configuration during its initial boot.

The user data script  updates system packages, installs the Nginx server, configures Nginx to start automatically, starts Nginx, and creates the landing page  
![Task 3 screenshot 3](images/task3-03.png)

**SSH Connection**  
I connected to the EC2 server using SSH  
![Task 3 screenshot 4](images/task3-04.png)

**Challenge Faced**  
The cloud-init startup script failed. Nginx didn’t install successfully.  
Used AI to troubleshoot the script failure and found out it failed at the scripts-user stage  
Investigated further to find out why it failed at that stage instead of manually installing Nginx and the landing page.

![Task 3 screenshot 5](images/task3-05.png)  
The failure was due to a blank line at the beginning of the user data script before the shebang  
![Task 3 screenshot 6](images/task3-06.png)

**Redeployment**

Launched a new instance with the fixed script, without the blank line

Cloud-init completed successfully, and nginx was installed  
![Task 3 screenshot 7](images/task3-07.png)

The landing page was accessible in the browser:  
![Task 3 screenshot 8](images/task3-08.png)

Then I allocated an Elastic IP to have a static IP address:  
![Task 3 screenshot 9](images/task3-09.png)

The web server was accessible on the Elastic IP:  
![Task 3 screenshot 10](images/task3-10.png)
