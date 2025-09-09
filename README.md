# Django Auth Demo

A simple Django project demonstrating user authentication (login, registration, logout, and profile management).  
This project is built with **Django 4.x** and serves as a starting point for authentication-based applications.

---

## 🚀 Features
- User registration
- User login & logout
- Password hashing & validation
- Django Admin enabled
- SQLite for development (PostgreSQL recommended for production)
- Environment variables support via `.env`
- Organized project structure with reusable apps (`accounts/`, `core/`)

---

## 🛠 Tech Stack
- [Python 3.x](https://www.python.org/)
- [Django 4.x](https://www.djangoproject.com/)
- [SQLite](https://www.sqlite.org/) (default) / PostgreSQL for production
- [Bootstrap 5](https://getbootstrap.com/) (optional frontend styling)

---

## 📂 Project Structure

auth-demo/
├── accounts
│ ├── migrations
│ ├── views.py
│ ├── models.py 
│ ├── urls.py 
│ └── serializers.py 
│
├── core
│ ├── settings.py 
│ ├── urls.py 
│ ├── wsgi.py 
│ └── asgi.py 
│
├── db.sqlite3
├── manage.py 
├── .gitignore
└── README.md

Create virtual environment

python3 -m venv .venv
source .venv/bin/activate  

Apply migrations




python manage.py migrate

Create superuser

python manage.py createsuperuser

Run development server

python manage.py runserver
