# Task 2: Containerization

## Time spent   
1 hour 30 minutes on containerization & fixing vulnerabilities, 30 minutes on documentation  
Total: **2 hours**

## Containerization  
Used AI to generate the Dockerfile

I chose Waitress instead of Flask development server because it is used when deploying the application beyond local coding.  
Installed Waitress and regenerated the `requirements.txt` file to include it

Then used AI to create .dockerignore file, which tells Docker which files to exclude from the build

## Vulnerability investigation  
The Dockerfile created by AI had 6 high vulnerabilities from the python:3.13-slim image  
Checked the vulnerabilities, which come from Debian packages inside the image and Python packages included in the image  
I used AI to understand and investigate docker image vulnerabilities.

![Initial Docker image vulnerability scan](images/task2-01.png)

Used a newer base patch image, python:3.13.18, which still had vulnerabilities  
![Vulnerability scan after selecting a newer Python base image](images/task2-02.png)

Updated the Dockerfile to update OS packages to get the latest security fixes for the vulnerabilities, upgrade pip, and install dependencies

After that, I configured the database connection for Docker by updating `.env` file and changed the DB\_URL from local to `host.docker.internal`, which allows the container to reach services running on the Windows host

I built the Docker image and verified it.  
![Built the Docker image](images/task2-03.png)

After successfully building the image, I ran the container on port 5000\. I passed `.env` when starting the container rather than copying it into the image so that the credentials are kept out of the image layers.  
![Started the application container](images/task2-04.png)

I did a vulnerability scan after building. After modifying the Dockerfile to update OS packages, 5 of the 6 high vulnerabilities were resolved, but 1 high vulnerability was present.  
Modified the file and updated the setuptools version from 70.30.0 to 84.1.0  
The scan also showed a ‘run as root’ policy failure. Added a non-root user in the Dockerfile

Then rebuild the image.  
The scan still reports an older version of setuptools. Runtime verification confirmed setuptools version 84.1.0  
I checked further and found out the old version of setuptools was present in pip’s embedded bom.cdx.json inventory.

Verified the database was successfully connected to the container:  
![Verified the database connection from the container](images/task2-05.png)  
The application is running as a container:  
![Verified the application running in the container](images/task2-06.png)  
## Challenges faced

- Base image vulnerabilities  
- Setuptools finding  
- Run as root policy failure
