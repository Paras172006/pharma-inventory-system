# Drug Inventory Management System

A web application developed for managing the inventory of drugs in a pharmaceutical company, with user management functionality. Built with Flask, SQLite, and Vanilla CSS with modern glassmorphism design.

## Features
- **User Authentication**: Secure registration, login, and logout functionalities utilizing `Flask-Login` and `Werkzeug` for password hashing.
- **Drug Inventory Management (CRUD)**:
  - Add new drugs with details such as name, description, quantity, and expiration date.
  - View a list of all existing drugs in an intuitive dashboard.
  - Edit existing drug details.
  - Delete drugs from the inventory.
- **Modern User Interface**: Custom responsive interface built with vanilla CSS focusing on aesthetics (glassmorphism, clean layouts).

## Technologies Used
- **Backend Framework**: Python with Flask
- **Database**: SQLite
- **ORM**: Flask-SQLAlchemy (simplifies database interactions and schema management)
- **Forms and Validation**: Flask-WTF and WTForms (ensures robust data validation and CSRF protection)
- **Frontend**: HTML5, Jinja2 Templates, Vanilla CSS

## Setup Process

### Prerequisites
- Python 3.7+ installed on your system.
- Git (optional, for version control).

### 1. Clone or Download the Repository
If you have received this project as a ZIP file, extract it to a folder. Otherwise, navigate to the project directory:
```bash
cd project
```

### 2. Set Up Virtual Environment
Create and activate a virtual environment to isolate the dependencies:
```bash
python -m venv venv

# For Windows:
.\venv\Scripts\activate

# For Linux/macOS:
source venv/bin/activate
```

### 3. Install Dependencies
Install the required Python packages from the `requirements.txt` file:
```bash
pip install -r requirements.txt
```

### 4. Initialize Database
The application is configured to automatically initialize the SQLite database `inventory.db` when you first run the server. However, you can also manually initiate it from a python shell if needed.

### 5. Run the Application
Start the Flask development server:
```bash
python app.py
```

### 6. Access the Application
Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

## Overview of the Code

- `app.py`: This is the main application file. It contains the configuration setup, initializations for `SQLAlchemy` and `Flask-Login`, and defines all the routing logic (`/login`, `/register`, `/dashboard`, `/drug/new`, etc.). 
- `models.py`: Defines the database schemas for the application using SQLAlchemy.
  - `User`: Stores user authentication information (`id`, `username`, `password_hash`).
  - `Drug`: Stores inventory details (`id`, `name`, `description`, `quantity`, `expiration_date`).
- `forms.py`: Defines the `Flask-WTF` forms for user interaction, abstracting HTML form creation and handling backend validation securely. Includes `RegistrationForm`, `LoginForm`, and `DrugForm`.
- `templates/`: Contains all Jinja2 HTML templates. `base.html` acts as the skeleton layout with a navigation bar and flash message container, which all other templates extend.
- `static/style.css`: Contains custom styling implementing a modern dark theme with glassmorphism effects, ensuring the UI is both beautiful and functional.
