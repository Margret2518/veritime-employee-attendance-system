# veritime-employee-attendance-system
A web-based employee attendance management system featuring GPS geofencing, facial recognition and automated attendance tracking.

> **Status:** early development. Django Admin and the custom user model are working. Attendance features are planned, not yet built.

## Planned features

- Automatic clock-in and clock-out, with break tracking
- Identity verification using facial recognition (one-to-one against the employee's own registered face)
- Geofencing: attendance is only recorded when the employee is inside authorised company premises
- Comparison of actual attendance against scheduled working hours (late arrivals, early departures)
- Role-based access for System Administrators, HR, Management and Employees
- Attendance reports and an administrator dashboard
- Support for multiple organisations

## Tech stack

Area & Technology 

Backend: Python, Django
Database: PostgreSQL (SQLite is used temporarily during development) 
Frontend: Web application (HTML, CSS, JavaScript) 
Biometrics: OpenCV and DeepFace (to be confirmed) 

## Currently implemented

- Django project with environment-based configuration (`.env`)
- Custom `User` model with roles: Admin, HR, Employee, Management
- Django Admin configured for the custom user model (role column, filters, search)

## Getting started (Windows, PowerShell)

### 1. Clone the repository

```powershell
git clone https://github.com/Margret2518/veritime-employee-attendance-system.git
cd veritime-employee-attendance-system
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Create your own `.env` file

Create a file named `.env` inside the `backend` folder. This file is ignored by Git and must never be committed.

Generate a new secret key:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Put the output in `backend/.env` like this:

```text
SECRET_KEY=paste-your-generated-key-here
```

### 5. Set up the database and create an administrator

```powershell
python .\backend\manage.py migrate
python .\backend\manage.py createsuperuser
```

### 6. Run the development server

```powershell
python .\backend\manage.py runserver
```

Open http://127.0.0.1:8000/admin/ and log in with the superuser you created.

## Project structure

```text
veritime-employee-attendance-system/
├── backend/        Django project (config/ settings, accounts/ users and roles)
├── frontend/       Web interface (planned)
├── database/       Database-related files
├── docs/           Requirements and design documentation
├── tests/          Tests
└── requirements.txt
```

## Roadmap

1. Project initiation and planning
2. Requirements engineering
3. System analysis and design
4. Development environment and backend setup
5. Frontend development
6. Backend feature development
7. Testing and quality assurance
8. Deployment

## Privacy and security

VeriTime will handle biometric data. Consent, secure storage and data minimisation are design requirements. Secrets are kept in environment variables and never committed.

## Author

Margret – BSc Computer Science (Software Engineering), University of Zambia
[GitHub: Margret2518](https://github.com/Margret2518)

## License

See the [LICENSE](LICENSE) file.