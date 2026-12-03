# DevOps Task Manager

A simple task management REST API built with **Python, Flask, and PostgreSQL**

The project demonstrates the development of a web application and its progression through containerization, cloud infrastructure deployment, infrastructure as code, CI/CD automation, and site reliability engineering.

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
| Docker | Application containerization (planned) |
| AWS | Cloud infrastructure and storage (planned) |
| Terraform | Infrastructure as Code (planned) |
| GitHub Actions | CI/CD automation (planned) |
| Prometheus and Grafana | Monitoring and observability (planned) |

## Project Structure

```text
devops-task-manager/
│
├── app/
│   ├── __init__.py
│   ├── models.py
│   └── routes.py
│
├── docs/
│   ├── task-1-version-control.md
│   ├── task-2-docker.md
│   ├── task-3-cloud-infrastructure.md
│   ├── task-4-cloud-storage.md
│   ├── task-5-terraform.md
│   ├── task-6-cicd.md
│   ├── task-7-monitoring-sre.md
│   └── ai-reflection.md
│
├── tests/
├── run.py
├── requirements.txt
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
git clone https://github.com/Carister/devops-task-manager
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

The application expects the `tasks` table to have the schema defined in `app/models.py`. For the current local setup, this table is created separately in PostgreSQL.

### 6. Run the application

```bash
python run.py
```

The API will be available at:

```text
http://127.0.0.1:5000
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

## Assessment Tasks

The project is being developed across the following assessment areas:

| Task | Description | Status |
|---|---|---|
| 1 | Version Control Integration | In progress |
| 2 | Containerization with Docker | Pending |
| 3 | Cloud Infrastructure | Pending |
| 4 | Cloud Storage and Networking | Pending |
| 5 | Infrastructure as Code | Pending |
| 6 | CI/CD Pipeline with Cloud Integration | Pending |
| 7 | Site Reliability Engineering | Pending |
| Bonus | Linux Virtualization and Hypervisor | Pending |

Detailed implementation notes, testing results, challenges, and AI usage declarations will be maintained in the `docs/` directory.

## Security Considerations

- Database credentials are stored in environment variables.
- The `.env` file is excluded from version control.
- `.env.example` may be used to document required environment variables without exposing secrets.
- Cloud access credentials and private keys should never be committed to the repository.
- Cloud firewall rules and storage permissions should follow the principle of least privilege.

## Documentation

Detailed documentation for each assessment task will be available in the [`docs/`](docs/) directory.
