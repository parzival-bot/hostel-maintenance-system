Hostel Maintenance Management System (HMMS)
This is a full-stack web application for managing hostel maintenance requests. It provides separate portals for students, wardens, and technicians with role-based access control.

Features
Student Portal: Register, login, submit complaints with priority, and track status.

Warden Portal: View all complaints, assign technicians, set deadlines, and update status.

Technician Portal: View assigned tasks, update task status ('In Progress', 'Resolved'), and manage availability.

Database: PostgreSQL with SQLAlchemy ORM.

Backend: Flask with a modular structure using Blueprints.

Frontend: HTML templates with Tailwind CSS, closely matching the provided UI designs.

Project Structure
First, create this complete folder and file structure in your project. All the files should be empty for now.

/hmms-project
    /hmms
        /auth
            __init__.py
            forms.py
            routes.py
        /student
            __init__.py
            forms.py
            routes.py
        /warden
            __init__.py
            forms.py
            routes.py
        /technician
            __init__.py
            routes.py
        /static
            /css
            /js
            /img
        /templates
            /auth
                login_student.html
                login_warden.html
                login_technician.html
                register_student.html
                register_warden.html
                register_technician.html
            /student
                dashboard.html
                create_complaint.html
            /warden
                dashboard.html
            /technician
                dashboard.html
            base.html
            index.html
        __init__.py
        models.py
        routes.py
    config.py
    wsgi.py
    requirements.txt
    seed.py
    .env

Setup and Installation
1. Prerequisites
Python 3.8+

PostgreSQL

Git

2. Create a Virtual Environment
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

3. Install Dependencies
(We will create the requirements.txt file next)

4. Database Setup (PostgreSQL)
Make sure your PostgreSQL server is running.

Create a new database and user.

CREATE DATABASE hmms_db;
CREATE USER youruser WITH PASSWORD 'yourpassword';
GRANT ALL PRIVILEGES ON DATABASE hmms_db TO youruser;

5. Configure Environment Variables
Create a .env file in the root directory (hmms-project) and add your database URI and a secret key:

SECRET_KEY=a_very_secret_and_long_random_string
DATABASE_URL=postgresql://youruser:yourpassword@localhost:5432/hmms_db

6. Run the Application
Once we have populated all the files, you will run these commands to set up the database and start the server:

# Install dependencies
pip install -r requirements.txt

# Initialize the database
flask db init
flask db migrate -m "Initial migration."
flask db upgrade

# Seed with sample data (optional)
python seed.py

# Run the app
flask run
