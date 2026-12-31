EVENTHUB - FULL-STACK STARTER PROJECT
=====================================

Technology:
- Frontend: HTML, CSS, Jinja templates
- Backend: Python Flask
- Database: MySQL

1. Install prerequisites
------------------------
Install Python 3 and MySQL Server (or MySQL Workbench).
Open a terminal inside this EventHub_FullStack folder.

2. Create and activate a virtual environment
--------------------------------------------
Windows:
    py -m venv venv
    venv\Scripts\activate

3. Install Python packages
--------------------------
    pip install -r requirements.txt

4. Create the database
----------------------
Open MySQL Workbench or the MySQL command line.
Run the complete contents of schema.sql.

5. Configure database credentials
---------------------------------
Default settings in app.py:
    host = localhost
    user = root
    password = empty
    database = eventhub

If your MySQL root account has a password, set it in PowerShell before running:
    $env:DB_PASSWORD="your_mysql_password"

Optional admin credential overrides:
    $env:ADMIN_USER="your_admin_name"
    $env:ADMIN_PASSWORD="your_strong_password"
    $env:SECRET_KEY="a-long-random-secret"

The demo admin login defaults are:
    Username: admin
    Password: admin123

Change these before using the site beyond local practice.

6. Start the website
--------------------
    python app.py

Open:
    http://127.0.0.1:5000

Admin dashboard:
    http://127.0.0.1:5000/admin/login

7. Features
-----------
- Display events from MySQL
- Register for an event
- Store registrations in MySQL
- Admin login
- Add and delete events
- View registration list and registration counts

IMPORTANT
---------
This is a learning/demo project, not production-ready.
Before public deployment, add secure password hashing and admin user storage,
CSRF protection, input validation, rate limiting, HTTPS, and proper secret
management. Do not use the demo admin credentials on a public website.
