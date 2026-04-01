# Sahjanand Medical - Complete Setup Guide

A Django-based medical e-commerce application with user authentication, product management, and order processing.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** (Python 3.13.12 recommended)
  - Check installation: `python --version`
  - Download from: https://www.python.org/downloads/
  
- **Node.js and pnpm** (for frontend assets - optional)
  - Node.js: https://nodejs.org/
  - Install pnpm: `npm install -g pnpm`
  - Only needed if you want to rebuild frontend assets

## Complete Setup Instructions

### Step 1: Navigate to Project Directory

Open PowerShell or Command Prompt and navigate to the project directory:

```powershell
cd D:\LEARNING\Sahjanand_Medical\Sahjanand_Medical\Sahjanand_Medical
```

### Step 2: Create Virtual Environment

Create a Python virtual environment to isolate project dependencies:

**PowerShell:**
```powershell
python -m venv .venv
```

**Command Prompt:**
```cmd
python -m venv .venv
```

### Step 3: Activate Virtual Environment

Activate the virtual environment:

**PowerShell:**
```powershell
.\.venv\Scripts\Activate.ps1
```

If you get an execution policy error in PowerShell, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Command Prompt:**
```cmd
.venv\Scripts\activate.bat
```

**Git Bash / Linux / macOS:**
```bash
source .venv/bin/activate
```

You should see `(.venv)` at the beginning of your command prompt when activated.

### Step 4: Install Python Dependencies

Install all required Python packages:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

This will install:
- Django 5.1.7
- django-allauth (authentication)
- django-crispy-forms (form styling)
- Pillow (image processing)
- ReportLab (PDF generation)
- And other dependencies

### Step 5: Run Database Migrations

Apply database migrations to set up the database schema:

```powershell
python manage.py migrate
```

This creates/updates the SQLite database (`db.sqlite3`) with all necessary tables.

### Step 6: (Optional) Build Frontend Assets

If you need to rebuild CSS/JavaScript assets, navigate to the frontend directory:

```powershell
cd frontend
pnpm install
pnpm run dev
cd ..
```

**Note:** The frontend assets are already built in the `static/` directory, so this step is only needed if you modify frontend files.

### Step 7: Run the Development Server

Start the Django development server:

```powershell
python manage.py runserver
```

The server will start at **http://127.0.0.1:8000/**

You should see output like:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Step 8: Access the Application

Open your web browser and navigate to:

- **Homepage:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin/

## Admin Access

Use these credentials to access the Django admin panel:

- **Email:** admin@gmail.com
- **Password:** test1234
- **Admin URL:** http://127.0.0.1:8000/admin/

## Quick Start (After Initial Setup)

Once you've completed the setup once, you only need to:

1. Navigate to project directory
2. Activate virtual environment: `.\.venv\Scripts\Activate.ps1`
3. Run server: `python manage.py runserver`

## Project Structure

```
Sahjanand_Medical/
├── accounts/          # User authentication app
├── config/            # Django project settings
├── main/              # Main application views
├── my_admin/          # Admin panel customization
├── templates/         # HTML templates
├── static/           # Static files (CSS, JS, images)
├── media/            # User-uploaded files
├── frontend/         # Frontend source files (SCSS, JS)
├── manage.py         # Django management script
├── requirements.txt  # Python dependencies
└── db.sqlite3        # SQLite database
```

## Common Commands

### Create a Superuser
```powershell
python manage.py createsuperuser
```

### Collect Static Files (for production)
```powershell
python manage.py collectstatic
```

### Make Migrations (after model changes)
```powershell
python manage.py makemigrations
python manage.py migrate
```

### Run Django Shell
```powershell
python manage.py shell
```

### Check for Issues
```powershell
python manage.py check
```

## Troubleshooting

### Issue: `python` command not found
**Solution:** Use `python3` instead, or ensure Python is added to your PATH.

### Issue: Virtual environment activation fails
**Solution:** 
- PowerShell: Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- Or use Command Prompt instead

### Issue: Port 8000 already in use
**Solution:** Run on a different port:
```powershell
python manage.py runserver 8080
```

### Issue: Module not found errors
**Solution:** Ensure virtual environment is activated and dependencies are installed:
```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Issue: Database errors
**Solution:** Delete `db.sqlite3` and run migrations again:
```powershell
Remove-Item db.sqlite3
python manage.py migrate
```

### Issue: Static files not loading
**Solution:** The static files should be in the `static/` directory. If missing, rebuild frontend:
```powershell
cd frontend
pnpm install
pnpm run dev
cd ..
```

## Features

- User authentication with email verification
- Product catalog with categories
- Shopping cart functionality
- Order management
- Prescription upload
- Admin dashboard
- Responsive design

## Technology Stack

- **Backend:** Django 5.1.7
- **Database:** SQLite (development)
- **Authentication:** django-allauth
- **Frontend:** Bootstrap 5, SCSS
- **Build Tool:** esbuild
- **Image Processing:** Pillow
- **PDF Generation:** ReportLab

## Development Notes

- The project uses SQLite for development (no additional database setup required)
- Email functionality is configured for Mailtrap (sandbox environment)
- Debug mode is enabled for development
- Static files are served automatically in development mode

## Support

For issues or questions, check:
- Django Documentation: https://docs.djangoproject.com/
- Project structure and code comments

---

**Happy Coding! 🚀**
