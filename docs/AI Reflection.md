1. What I used AI for: Across the assessment, I used ChatGPT for guidance, learning, and understanding, as well as troubleshooting  
   Task 1- I used AI to create the initial project structure and code, understand the model and routes, and review APIs  
   Task 2- I used it to create the Dockerfile, troubleshoot Docker Scout vulnerability issues, and understand vulnerability scan results  
   Task 3- I used it to draft the user data script, Nginx configuration, and troubleshoot user data script failures on the instance  
   Task 4- I used AI to get AWS CLI commands to retrieve files from S3  
   Task 5- I used AI to create the Terraform configuration, troubleshoot Terraform validate errors, understand the output from terraform plan, and get commands to test SSH connectivity  
   Task 6- I used it to create the GitHub Actions workflow, understand AWS roles and permissions that I needed for the pipeline to work, troubleshoot pipeline failures, and incorporate automated app tests in the pipeline  
   Task 7- I used it to create the monitoring configuration and set up alert rules in Grafana  
     
2. What tools I used  
   I used ChatGPT for technical guidance, to understand requirements, and troubleshoot  
   I didn’t use any spec-driven tools or agent frameworks  
   I structured the work around the tasks, broke the tasks into stages, understood the requirements and technology needed, implemented the configuration, tested, troubleshot, and documented it  
   I worked incrementally rather than building everything at once and also verified the operation using app endpoints, command outputs, AWS console, and monitoring dashboards  
     
3. Example where AI suggestion improved my work  
   In the GitHub OIDC setup in Task 6  
   I needed to understand how I could securely authenticate GitHub to AWS without exposing secrets, what pre-steps I needed to take, and which roles in AWS I had to define  
   The prompt:  
   How can I securely deploy and authenticate my Flask app from GitHub to AWS without exposing secrets, and what do I need to set up in GitHub and in AWS  
     
   This helped me to implement OIDC authentication, with an IAM role assumed by GitHub and Systems Manager  
     
4. Example where AI output was wrong  
   In Task 3, when I realized the user data script failed after launching the instance and did troubleshooting and found out that Nginx didn’t successfully start, the AI gave commands to install Nginx from the terminal manually and to create the landing page  
   I realized doing this manually would bypass the use of user data script on the instance, which runs during initial instance provisioning. So I launched a new instance with the modified user data script, and this ensured the successful installation of Nginx and the landing page.  
     
5. Two decisions I made without AI  
   Using a separate instance for monitoring- while setting up Grafana and Prometheus, I checked the available memory on the app server, and since the instance type is a t3.micro, memory would have become an issue because Prometheus and Grafana consume a lot of memory  
   I therefore decided to launch a new instance and dedicate it to monitoring purposes  
   I trusted this decision because I could see resource constraints and wanted to avoid adding resource pressure on the application server  
     
   Using GitHub OIDC instead of AWS Access keys- I wanted the deployment to use temporary credentials and IAM roles scoped to the deployment  
   I trusted this decision because deployment automation should not introduce credential management risks  
     
6. Configuration/infrastructure I would struggle to defend  
   In the GitHub Actions workflow, deploy.yml, I would struggle to explain some steps of the  AWS Systems Manager deployment stage, especially the commands and the process of downloading, extracting, and loading the artifacts on the EC2 instance.  
     
   I understand the overall workflow, but I’m not fully confident explaining every command, failure handling, and rollback  
   I will revisit this configuration so I can fully understand each step and the commands  
   

   

   

   

   

   

   

   

   