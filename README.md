# DevOps Task Manager

A DevOps Task Management app built with **Python, Flask, and PostgreSQL**.

This project demonstrates the development and deployment of a web application through containerization, AWS cloud infrastructure, Infrastructure as Code, CI/CD automation, cloud storage integration, and monitoring.

## Project Overview

The DevOps Task Manager is a RESTful API that allows users to create, retrieve, update, and delete tasks.

Each task contains:
- A unique ID
- A title
- A description
- A status (`pending`, `in_progress`, or `completed`)
- Creation and update timestamps

The application uses PostgreSQL for persistent data storage and Flask-SQLAlchemy for database interaction.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application programming language |
| Flask | Web application framework |
| PostgreSQL | Relational database |
| Flask-SQLAlchemy | Database ORM |
| Psycopg | PostgreSQL database driver |
| python-dotenv | Environment variable management |
| Git and GitHub | Version control and source code hosting |
| Docker | Application containerization |
| Docker Compose | Multi-container application management |
| AWS EC2 | Cloud virtual machines |
| AWS S3 | Cloud storage for assessment and deployment artifacts |
| AWS IAM and OIDC | Identity and access management for secure CI/CD authentication |
| AWS Systems Manager (SSM) | Remote deployment command execution |
| Nginx | Web server and reverse proxy |
| Terraform | Infrastructure as Code |
| GitHub Actions | CI/CD automation |
| Prometheus | Metrics collection and monitoring |
| Node Exporter | Linux server metrics collection |
| Grafana | Monitoring dashboards and alerting |

## Project Structure

```text
devops-task-manager/
│
├── app/
│   ├── __init__.py
│   ├── models.py
│   └── routes.py
│
├── database/
│   └── init/
│       └── 01-create-tables.sql
│
├── docs/
│   ├── images/
│   ├── Task1.md
│   ├── Task2.md
│   ├── Task3.md
│   ├── Task4.md
│   ├── Task5md
│   ├── Task6.md
│   ├── Task7.md
│   ├── Task7-Incident-response.md
│   └── AI Reflection
│
├── tests/
│   └── test_routes.py
│
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── .terraform.lock.hcl
│
├── .github/
│   └── workflows/
│       └── deploy.yml
│
├── run.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── .gitignore
└── README.md
```

## Application Features

- Create new tasks.
- Retrieve all tasks.
- Retrieve an individual task by ID.
- Update task details and status.
- Delete tasks.
- Check application and database health through a health endpoint.
- Store task records in PostgreSQL.
- Run the application in a Docker container.
- Deploy the application to AWS EC2.
- Automate application testing and deployment through GitHub Actions.
- Monitor server metrics and application-server availability.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application welcome message |
| GET | `/health` | Application and database health check |
| GET | `/tasks` | Retrieve all tasks |
| POST | `/tasks` | Create a task |
| GET | `/tasks/<id>` | Retrieve a task by ID |
| PUT | `/tasks/<id>` | Update a task |
| DELETE | `/tasks/<id>` | Delete a task |

## Local Development Setup

### Prerequisites

Ensure you have the following installed:

- Python 3
- PostgreSQL
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Carister/devops-task-manager.git
cd devops-task-manager
```

### 2. Create and activate a virtual environment

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
FLASK_APP=run.py
FLASK_DEBUG=True
DATABASE_URL=postgresql+psycopg://task_manager_user:YOUR_PASSWORD@localhost:5432/devops_task_manager
```

Replace `YOUR_PASSWORD` with your PostgreSQL application user's password.

### 5. Set up the PostgreSQL database

Create a PostgreSQL database named:

```text
devops_task_manager
```

Create a database user named:

```text
task_manager_user
```

Ensure the user owns the database and has the necessary permissions.

Initialize the tasks table using the SQL script:

```text
database/init/01-create-tables.sql
```

### 6. Run the application

```bash
python run.py
```

The API will be available at:

```text
http://127.0.0.1:5000
```

## Docker Deployment

The application is containerized using Docker and runs with Waitress as its production WSGI server.

Build the image:

```bash
docker build -t devops-task-manager:1.0 .
```

Run the container:

```bash
docker run -d -p 5000:5000 --env-file .env devops-task-manager:1.0
```

For the multi-container application, Docker Compose is used to run the Flask application and PostgreSQL database together.

Validate the Compose configuration:

```bash
docker compose config
```

Start the services:

```bash
docker compose up -d --build
```

Check running containers:

```bash
docker compose ps
```

## Example API Usage

### Create a task

**Request:**

```http
POST /tasks
Content-Type: application/json
```

```json
{
    "title": "Learn Docker",
    "description": "Containerize the Flask application"
}
```

### Update a task

**Request:**

```http
PUT /tasks/1
Content-Type: application/json
```

```json
{
    "status": "in_progress"
}
```

### Health check

**Request:**

```http
GET /health
```

**Successful response:**

```json
{
    "database": "connected",
    "status": "healthy"
}
```

## AWS Deployment and Infrastructure

The application is deployed to an Amazon EC2 Linux instance.

The cloud infrastructure includes:

- Amazon EC2 for hosting the application.
- An Elastic IP for a consistent public IP address.
- Security groups controlling inbound and outbound traffic.
- Nginx as a reverse proxy.
- Docker Compose for running the application and PostgreSQL.
- AWS Systems Manager for remote deployment commands.

The application is accessible through:

- Application health endpoint: `http://52.7.201.98/health`
- Tasks endpoint: `http://52.7.201.98/tasks`

The Terraform configuration provisions a separate AWS environment containing a VPC, subnet, internet gateway, route table, security group, and EC2 instance.

## Cloud Storage

Amazon S3 is used for cloud storage.

The project includes:
- A private S3 bucket.
- Server-side encryption using SSE-S3.
- Public access blocked.
- Upload and retrieval of files using the AWS CLI.
- Storage of CI/CD deployment artifacts under the `artifacts/` prefix.

File integrity was verified by comparing SHA256 checksums of the original and downloaded files.

## CI/CD Pipeline

GitHub Actions automates the application testing, container build, and deployment process.

The pipeline is triggered by pushes to the `main` branch and can also be started manually.

The workflow performs the following steps:

1. Checks out the source code.
2. Installs Python dependencies.
3. Runs automated tests using pytest.
4. Builds the Docker image.
5. Packages the image and deployment configuration.
6. Authenticates to AWS using GitHub OIDC and temporary IAM credentials.
7. Uploads deployment artifacts to Amazon S3.
8. Uses AWS Systems Manager to execute deployment commands on the EC2 instance.
9. Starts or updates the application services.
10. Verifies deployment using the application health endpoint.

The deployment process avoids storing long-lived AWS access keys in GitHub repository secrets.

## Monitoring and Observability

The monitoring environment uses Prometheus, Node Exporter, and Grafana.

- **Node Exporter:** Collects Linux server metrics from the application EC2 instance.
- **Prometheus:** Scrapes and stores metrics from the application server and its own monitoring service.
- **Grafana:** Displays monitoring metrics through a dashboard and evaluates alert rules.

The Grafana dashboard includes:

- CPU usage.
- Memory usage.
- Disk usage.
- Application server availability.

Four alert rules are configured:

| Alert | Condition | Severity |
|---|---|---|
| ApplicationServerDown | Target unavailable for 1 minute | Critical |
| HighCPUUsage | CPU usage above 80% for 5 minutes | Warning |
| HighMemoryUsage | Memory usage above 85% for 5 minutes | Warning |
| HighDiskUsage | Disk usage above 90% for 5 minutes | Critical |

Email notifications are configured through Grafana.

The monitoring and incident response procedures are documented in the `docs/` directory.

## Automated Testing

The application includes automated API tests using pytest.

Run the tests locally:

```bash
python -m pytest -v
```

The GitHub Actions workflow also executes the tests before building and deploying the application.


## Security Considerations

- Database credentials are stored in environment variables.
- Environment files are excluded from version control.
- Cloud access credentials and private keys are not committed to the repository.
- GitHub Actions authenticates to AWS using OIDC and temporary credentials.
- S3 public access is blocked and server-side encryption is enabled.
- EC2 security groups restrict administrative and monitoring access.
- The Docker application runs as a non-root user.
- Terraform state files and sensitive variable files are excluded from version control.
- AWS IAM permissions are configured to limit access to required resources.

## Documentation

Detailed implementation notes, configuration steps, testing results, challenges, and supporting evidence are maintained in the docs/ directory

The documentation includes:

- Task 1: Version Control Integration
- Task 2: Docker Containerization
- Task 3: Cloud Infrastructure
- Task 4: Cloud Storage
- Task 5: Terraform Infrastructure as Code
- Task 6: CI/CD Pipeline
- Task 7: Monitoring and Site Reliability Engineering
- Incident Response Procedures
- AI Usage Reflection

Supporting screenshots are maintained in `docs/images/`.
