# DevOps Task Manager

A DevOps Task Management application built with **Python, Flask, and
PostgreSQL**.

This project demonstrates the development and deployment of a web
application through version control, containerization, AWS cloud
infrastructure, Infrastructure as Code, CI/CD automation, cloud storage
integration, and monitoring.

## Project Overview

The DevOps Task Manager is a RESTful API that allows users to create,
retrieve, update, and delete tasks.

Each task contains: - A unique ID - A title - A description - A status
(`pending`, `in_progress`, or `completed`) - Creation and update
timestamps

The application uses PostgreSQL for persistent data storage and
Flask-SQLAlchemy for database interaction.

## Technology Stack

  -----------------------------------------------------------------------
  Technology                          Purpose
  ----------------------------------- -----------------------------------
  Python                              - Application programming language

  Flask                               - Web application framework

  PostgreSQL                          - Relational database

  Flask-SQLAlchemy                    - Database ORM

  Psycopg                             - PostgreSQL database driver

  python-dotenv                       - Environment variable management

  Git and GitHub                      - Version control and source code
                                      hosting

  Docker                              - Application containerization

  Docker Compose                      - Multi-container application
                                      management

  AWS EC2                             - Cloud virtual machines

  AWS S3                              - Cloud storage for assessment and
                                      deployment artifacts

  AWS IAM and OIDC                    - Identity and access management for
                                      secure CI/CD authentication

  AWS Systems Manager (SSM)           - Remote deployment command execution

  Nginx                               - Web server and reverse proxy

  Terraform                           - Infrastructure as Code

  GitHub Actions                      - CI/CD automation

  Prometheus                          - Metrics collection and monitoring

  Node Exporter                       - Metrics collection

  Grafana                             - Monitoring dashboards and alerting
  -----------------------------------------------------------------------

## Repository Structure

``` text
devops-task-manager/
├── .github/
│   └── workflows/
│       ├── aws-oidc-test.yml
│       └── deploy.yml
├── app/
│   ├── __init__.py
│   ├── models.py
│   └── routes.py
├── database/
│   └── init/
│       └── 01-create-tables.sql
├── docs/
│   ├── images/
│   ├── AI Reflection.md
│   ├── Task1.md
│   ├── Task2.md
│   ├── Task3.md
│   ├── task4.md
│   ├── task5.md
│   ├── task6.md
│   ├── task7.md
│   └── Task7-Incident Response Procedure.md
├── s3-upload/
│   └── assessment-storage-test.txt
├── terraform/
│   ├── .gitignore
│   ├── .terraform.lock.hcl
│   ├── main.tf
│   ├── outputs.tf
│   ├── provider.tf
│   └── variables.tf
├── tests/
│   └── test_routes.py
├── .dockerignore
├── .gitignore
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── run.py
├── assessment-storage-test.txt
└── README.md
```

> Terraform working directories, state files, variable files containing
> secrets, and saved plan files should not be committed. The tree above
> intentionally omits generated Terraform working files and the local
> saved plan.

## Application Features

-   Create new tasks.
-   Retrieve all tasks.
-   Retrieve an individual task by ID.
-   Update task details and status.
-   Delete tasks.
-   Check application and database health through a health endpoint.
-   Store task records in PostgreSQL.
-   Run the application and database using Docker Compose.
-   Deploy the application to AWS EC2.
-   Automate testing and deployment through GitHub Actions.
-   Monitor Linux server metrics and application-server scrape
    availability.

## API Endpoints

  Method   Endpoint        Description
  -------- --------------- ---------------------------------------
  GET      `/`             Application welcome message
  GET      `/health`       Application and database health check
  GET      `/tasks`        Retrieve all tasks
  POST     `/tasks`        Create a task
  GET      `/tasks/<id>`   Retrieve a task by ID
  PUT      `/tasks/<id>`   Update a task
  DELETE   `/tasks/<id>`   Delete a task

## Local Development Setup

### Prerequisites

-   Python 3
-   PostgreSQL
-   Git

### 1. Clone the repository

``` bash
git clone https://github.com/Carister/devops-task-manager.git
cd devops-task-manager
```

### 2. Create and activate a virtual environment

On Windows PowerShell:

``` powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On Linux/macOS:

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root. Use the database username
created during the PostgreSQL setup:

``` env
FLASK_APP=run.py
FLASK_DEBUG=True
DATABASE_URL=postgresql+psycopg://devops_task_user:YOUR_PASSWORD@localhost:5432/devops_task_manager
```

Replace `YOUR_PASSWORD` with the password for `devops_task_user`. Do not
commit the `.env` file.

### 5. Set up the PostgreSQL database

Create a database named:

``` text
devops_task_manager
```

Create the database user:

``` text
devops_task_user
```

Ensure this user has the required permissions on the database. The SQL
initialization script is located at:

``` text
database/init/01-create-tables.sql
```

### 6. Run the application

``` bash
python run.py
```

The API will be available at:

``` text
http://127.0.0.1:5000
```

## Docker Deployment

The application is containerized using Docker and runs with Waitress as
its WSGI server.

Build the application image:

``` bash
docker build -t devops-task-manager:1.0 .
```

For the complete multi-container setup, use Docker Compose to run Flask
and PostgreSQL together:

``` bash
docker compose config
docker compose up -d --build
docker compose ps
```

The Compose configuration uses environment variables for database
configuration. Refer to the Task 2 and Task 6 documentation for the
exact local and deployment configuration used during the assessment.

## Example API Usage

### Create a task

``` http
POST /tasks
Content-Type: application/json
```

``` json
{
  "title": "Learn Docker",
  "description": "Containerize the Flask application"
}
```

### Update a task

``` http
PUT /tasks/1
Content-Type: application/json
```

``` json
{
  "status": "in_progress"
}
```

### Health check

``` http
GET /health
```

A successful response has the following structure:

``` json
{
  "database": "connected",
  "status": "healthy"
}
```

## AWS Deployment and Infrastructure

The application is deployed to an Amazon EC2 Linux instance.

The application environment includes: - Amazon EC2 for hosting the
application. - An Elastic IP for a consistent public IP address. -
Security groups controlling inbound and outbound traffic. - Nginx as a
reverse proxy. - Docker Compose for running the Flask application and
PostgreSQL. - AWS Systems Manager for remote deployment commands.

The application endpoints are:

-   Health check: `http://52.7.201.98/health`
-   Tasks API: `http://52.7.201.98/tasks`

These public endpoints depend on the EC2 instance and related AWS
resources remaining active.

The Terraform configuration provisions a separate AWS environment
containing a VPC, subnet, internet gateway, route table, security group,
and EC2 instance.

## Cloud Storage

Amazon S3 is used for cloud storage.

The implementation includes: - A private S3 bucket. - Server-side
encryption using SSE-S3. - S3 Block Public Access enabled. - File upload
and retrieval using the AWS CLI. - Storage of CI/CD deployment artifacts
under the `artifacts/` prefix.

File integrity was checked by comparing the SHA256 checksums of the
original and downloaded files.

## CI/CD Pipeline

GitHub Actions automates application testing, container image building,
and deployment.

The deployment workflow runs on pushes to the `main` branch and can also
be started manually. It:

1.  Checks out the source code.
2.  Installs Python dependencies.
3.  Runs automated tests using pytest.
4.  Builds the Docker image.
5.  Packages the image and deployment configuration.
6.  Authenticates to AWS using GitHub OIDC and temporary IAM
    credentials.
7.  Uploads deployment artifacts to Amazon S3.
8.  Uses AWS Systems Manager (SSM) to execute deployment commands on the
    EC2 instance.
9.  Starts or updates the application services.
10. Verifies the deployment through the application health endpoint.

The repository also contains a separate workflow for testing GitHub OIDC
authentication.

## Monitoring and Observability

The monitoring setup uses Prometheus, Node Exporter, and Grafana.

-   **Node Exporter** collects Linux server metrics from the application
    EC2 instance.
-   **Prometheus** scrapes and stores metrics from Node Exporter and its
    own monitoring service.
-   **Grafana** displays the collected metrics in a dashboard and
    evaluates alert rules.

The Grafana dashboard includes: - CPU usage. - Memory usage. - Disk
usage. - Application-server target availability.

Four Grafana-managed alert rules are configured:

  -------------------------------------------------------------------------
  Alert                     Condition               Severity
  ------------------------- ----------------------- -----------------------
  `ApplicationServerDown`   The application-server  Critical
                            Node Exporter scrape    
                            target is unavailable   
                            for 1 minute            

  `HighCPUUsage`            CPU usage exceeds 80%   Warning
                            for 5 minutes           

  `HighMemoryUsage`         Memory usage exceeds    Warning
                            85% for 5 minutes       

  `HighDiskUsage`           Disk usage exceeds 90%  Critical
                            for 5 minutes           
  -------------------------------------------------------------------------

**Monitoring distinction:** `ApplicationServerDown` evaluates the
Prometheus `up` metric for the application-server scrape target. In this
setup, that target is Node Exporter on port `9100`. A firing alert
therefore means Prometheus cannot successfully scrape that exporter; it
does not, by itself, establish that the Flask API or PostgreSQL database
is down. The application's `/health` endpoint is checked separately to
verify application and database health.

Email notifications are configured through Grafana. The monitoring setup
and incident response procedures are documented in the `docs/`
directory.

## Automated Testing

The application includes API tests using pytest.

Run the tests locally:

``` bash
python -m pytest -v
```

The deployment workflow runs the tests before building and deploying the
application.

## Security Considerations

-   Database credentials are stored in environment variables and are not
    committed to the repository.
-   Environment files are excluded from version control.
-   Cloud access credentials and private keys are not committed to the
    repository.
-   GitHub Actions authenticates to AWS using OIDC and temporary
    credentials.
-   S3 Block Public Access is enabled and server-side encryption is
    configured.
-   EC2 security groups restrict administrative and monitoring access.
-   The Docker application runs as a non-root user.
-   Terraform state files, saved plans, and variable files are excluded
    from version control.
-   AWS IAM permissions are scoped to the resources required by the
    deployment.

## Documentation

Detailed implementation notes, configuration steps, testing results,
challenges, and supporting evidence are in `docs/`.

The documentation covers:

-   Task 1: Version Control Integration and Application Development
-   Task 2: Docker Containerization
-   Task 3: Cloud Infrastructure
-   Task 4: Cloud Storage
-   Task 5: Terraform Infrastructure as Code
-   Task 6: CI/CD Pipeline
-   Task 7: Monitoring and Site Reliability Engineering
-   Incident Response Procedures
-   AI Usage Reflection

Supporting screenshots are stored in `docs/images/`.
