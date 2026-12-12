# M&WFiT – Gym Management Website

A web-based Gym Management System developed using **Python, Django, HTML, CSS, JavaScript, and SQLite**.

M&WFiT aims to provide a complete platform for gym visitors, members, staff, branch managers, and gym administrators.

## 1. Project Overview

The project consists of three major sections:

- **Public Website:** Provides gym information, branches, facilities, membership plans, offers, and contact details.
- **Member Portal:** Supports member registration, enrollment, membership information, and member-related activities.
- **Admin Management:** Supports management of gym operations, including branches, memberships, offers, enrollments, and staff.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| Framework | Django 5.2.20 |
| Frontend | HTML5, CSS3, JavaScript |
| Database | SQLite |
| Image Handling | Pillow |
| Version Control | Git |

## 3. Project Structure

```text
MWFIT_GYM/
│
├── apps/
│   ├── accounts/
│   ├── branches/
│   ├── contact/
│   ├── enrollments/
│   ├── facilities/
│   ├── fitness_benefits/
│   ├── memberships/
│   ├── offers/
│   ├── public_website/
│   └── staff/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── media/
│   └── facilities/
│
├── static/
│   ├── css/
│   │   └── public/
│   ├── images/
│   └── js/
│       └── public/
│
├── templates/
│   ├── admin/
│   ├── member/
│   └── public/
│       └── enrollments/
│
├── manage.py
├── requirements.txt
├── README.md
└── db.sqlite3
```

## 4. Available Modules

### Public Website
- Home
- About
- Branches
- Facilities
- Fitness Benefits
- Membership Plans
- Offers
- Contact

### Enrollment and Member Management
- Member Enrollment
- Member Accounts
- Membership Information

### Administrative Modules
- Branch Management
- Facility Management
- Membership Management
- Offer Management
- Enrollment Management
- Staff Management

## 5. Installation and Setup

### Step 1 – Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project directory:

```bash
cd MWFIT_GYM
```

### Step 2 – Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate
```

### Step 3 – Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4 – Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5 – Create an Admin Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create your administrator account.

### Step 6 – Verify Django Configuration

```bash
python manage.py check
```

### Step 7 – Run the Development Server

```bash
python manage.py runserver
```

Open the website:

```text
http://127.0.0.1:8000/
```

Access the Django administration panel:

```text
http://127.0.0.1:8000/admin/
```

## 6. Useful Django Commands

| Purpose | Command |
|---|---|
| Start server | `python manage.py runserver` |
| Check configuration | `python manage.py check` |
| Create migrations | `python manage.py makemigrations` |
| Apply migrations | `python manage.py migrate` |
| Create superuser | `python manage.py createsuperuser` |
| Run tests | `python manage.py test` |
| Show migrations | `python manage.py showmigrations` |

## 7. Development Notes

- Keep Django applications inside the `apps/` directory.
- Store reusable HTML templates inside `templates/`.
- Store CSS, JavaScript, and frontend images inside `static/`.
- Store user-uploaded images and files inside `media/`.
- Keep database migrations inside each application's `migrations/` directory.
- Do not commit your virtual environment or sensitive configuration files to Git.

## 8. Git Ignore

Recommended `.gitignore` entries:

```gitignore
# Virtual Environment
.venv/
venv/

# Python Cache
__pycache__/
*.py[cod]

# Django
*.log
db.sqlite3

# Environment Variables
.env

# IDE
.vscode/
.idea/

# Testing and Code Quality
.pytest_cache/
.mypy_cache/
.ruff_cache/

# User Uploaded Media
media/
```

**Important:** Keep a backup of your local database and uploaded media. Excluding them from Git does not create a backup.

## 9. Project Status

M&WFiT is under active development. Additional member portal features, administrative permissions, payment management, reporting, and deployment configuration can be added as development progresses.

---

**M&WFiT – Train Strong. Live Strong.**