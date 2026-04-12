# Programmer To-Do List

A task management web application built with Django.

## Prerequisites

- Python 3.8+
- pip (Python package installer)

## Dependencies
- Django (4.2.7)
- Pillow (10.1.0)
- django-crispy-forms (2.0)
- crispy-bootstrap4 (2022.1)

See `requirements.txt` for the full list of required packages.

## How to Run Locally

Follow these steps to set up and run the project on your local machine:

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-directory>
cd programmer_todolist
```

### 2. Create and Activate a Virtual Environment

It is recommended to use a virtual environment to manage dependencies.

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS and Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

Install the required Python packages using pip:

```bash
pip install -r requirements.txt
```

### 4. Run Database Migrations

Apply the database migrations to set up the SQLite database:

```bash
python manage.py migrate
```

*(Note: If you need to start fresh, ensure you create a superuser for admin access: `python manage.py createsuperuser`)*

### 5. Start the Development Server

Run the Django development server:

```bash
python manage.py runserver
```

You can now access the application by navigating to [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your web browser.
