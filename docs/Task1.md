# Task 1: Version Control and Application Development

## Time spent   
2 hours on app development and setup, 1 hour on documentation  
Total: **3 hours**

## Technology choices  
I chose Python as the programming language for my web app since I’m already familiar with the language  
I used Flask as the framework because it’s lightweight and would get me a working site without having a complex setup. I used AI to get the initial project structure and code  
I used PostgreSQL as my database and used AI to define the schema.  
I chose the Task Manager web app because it would easily demonstrate all CRUD operations

## Implementation   
I started by creating the repository, then created the project structure files locally and connected the GitHub repository.   
I installed Flask and created the PostgreSQL schema.  
I set up Python virtual environment to isolate project dependencies from system python

## Dependencies installed

- Flask web app as the framework  
- Flask-SQLAlchemy to connect Flask app to PostgreSQL database through SQLAlchemy  
- Psycopg as the PostgreSQL driver  
- Python\_dotenv to load env variables from `.env`

I used SQLAlchemy because it would allow me to define database tables as python models instead of writing every database operation manually.

I saved the dependencies by generating `requirements.txt`, this would allow someone else to recreate the environment.

## PostgreSQL installation and database setup  
I then downloaded PostgreSQL from the official site and selected port 5432 when installing it  
I connected to PostgreSQL using SQL Shell

After successfully connecting to the PostgreSQL server, I created the database(devops\_task\_manager) and user (devops\_task\_user) and verified the database and user  
Then, I connected to the database:

![Connected to the PostgreSQL database](images/task1-01.png)

After connecting to the database, I created the database table to store tasks for my app and verified the table:  
![Created and verified the tasks table](images/task1-02.png)

Then I inserted a test task and retrieved it:  
![Inserted and retrieved a test task](images/task1-03.png)

After retrieving the task from the database, I connected my Flask app to the database using Flask-SQLAlchemy  
I created `.env` file to store the database password and other secrets

## Database model  
Then created the database model to define how the application data will be represented in the database (app/[models.py](http://models.py)). Added to\_dict to convert a task into a dictionary to be used when returning JSON responses.

## Application configuration  
Then configured the Flask application (app/\_\_init\_\_.py)  
### Application routes  
Then created the application routes (app/[routes.py](http://routes.py)). Created a simple REST API that supports CRUD operations.   
### Entry point configuration  
Then configured the application entry point ([run.py](http://run.py)). This starts the application on port 5000 and binds it to 0.0.0.0 to allow access from outside my machine once it’s deployed.

Then I started the app by running python [run.py](http://run.py) inside the virtual environment  
![Started the Flask application](images/task1-04.png)

Verified that the Flask app and PostgreSQL are working. The app is successfully connected to the database  
![Verified the application and database connection](images/task1-05.png)  
Viewed the tasks in the database:  
![Viewed task records in PostgreSQL](images/task1-06.png)

Tested CRUD operations to ensure they were working end-to-end:

Created a task;  
*body \= @{*  
*\>\>     title \= "Learn Docker"*  
*\>\>     description \= "Containerize the Flask application"*  
*\>\> } \| ConvertTo-Json*  
*(.venv) PS C:\\Users\\mongi\\devops-task-manager\>*   
*(.venv) PS C:\\Users\\mongi\\devops-task-manager\> Invoke-RestMethod \-Uri http\://127.0.0.1:5000/tasks \-Method Post \-ContentType "application/json" \-Body \$body*

*created\_at  : 2026-12-04T01:50:42.800688+03:00*  
*description : Containerize the Flask application*  
*id          : 2*  
*status      : pending*  
*title       : Learn Docker*  
*updated\_at  : 2026-12-04T01:50:42.800730+03:00*

Retrieved it;  
 *Invoke-RestMethod \-Uri http\://127.0.0.1:5000/tasks/2 \-Method Get*

*created\_at  : 2026-12-04T01:50:42.800688+03:00*  
*description : Containerize the Flask application*  
*id          : 2*  
*status      : pending*  
*title       : Learn Docker*  
*updated\_at  : 2026-12-04T01:50:42.800730+03:00*

Updated its status;  
*(.venv) PS C:\\Users\\mongi\\devops-task-manager\> \$body \= @{*  
*\>\>     status \= "in\_progress"*  
*\>\> } \| ConvertTo-Json*  
*(.venv) PS C:\\Users\\mongi\\devops-task-manager\>*   
*(.venv) PS C:\\Users\\mongi\\devops-task-manager\> Invoke-RestMethod \-Uri http\://127.0.0.1:5000/tasks/2 \-Method Put \-ContentType "application/json" \-Body \$body*

*created\_at  : 2026-12-04T01:50:42.800688+03:00*  
*description : Containerize the Flask application*  
*id          : 2*  
*status      : in\_progress*  
*title       : Learn Docker*  
*updated\_at  : 2026-12-04T01:51:55.460407+03:00*

Retrieved all tasks;  
*(.venv) PS C:\\Users\\mongi\\devops-task-manager\> Invoke-RestMethod \-Uri http\://127.0.0.1:5000/tasks \-Method Get*

*created\_at  : 2026-12-04T01:12:57.324866+03:00*  
*description : Build a Flask application connected to PostgreSQL*  
*id          : 1*  
*status      : pending*  
*title       : Set up DevOps assessment project*  
*updated\_at  : 2026-12-04T01:12:57.324866+03:00*

*created\_at  : 2026-12-04T01:50:42.800688+03:00*  
*description : Containerize the Flask application*  
*id          : 2*  
*status      : in\_progress*  
*title       : Learn Docker*  
*updated\_at  : 2026-12-04T01:51:55.460407+03:00*

Deleted the task I created;  
*(.venv) PS C:\\Users\\mongi\\devops-task-manager\> Invoke-RestMethod \-Uri http\://127.0.0.1:5000/tasks/2 \-Method Delete*

*message*                    
*\-------*                    
*Task deleted successfully*

Verified the deletion;  
*(.venv) PS C:\\Users\\mongi\\devops-task-manager\> Invoke-RestMethod \-Uri http\://127.0.0.1:5000/tasks \-Method Get*

*created\_at  : 2026-12-04T01:12:57.324866+03:00*  
*description : Build a Flask application connected to PostgreSQL*  
*id          : 1*  
*status      : pending*  
*title       : Set up DevOps assessment project*  
*updated\_at  : 2026-12-04T01:12:57.324866+03:00*
