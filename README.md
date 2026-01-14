# Employee Management System with QR Code Attendance

## 📌 Project Description

The Employee Management System with QR Code Attendance is a web-based
application developed using Django. It helps organizations manage
employee records and track attendance securely using QR code scanning.

This project is designed for educational purposes and demonstrates
authentication, database handling, QR code generation, and attendance
management.

## 🎯 Objectives

-   Digitize employee attendance
-   Reduce manual attendance errors
-   Improve employee record management
-   Learn Django full-stack development

## 🛠️ Technologies Used

-   Backend: Python, Django
-   Frontend: HTML, CSS, JavaScript
-   Database: SQLite3
-   Authentication: Django Auth System
-   QR Code: Python QR libraries
-   OS: Windows

## ✨ Features

### Admin Module

-   Secure admin login
-   Add, update, delete employees
-   Generate QR codes
-   View attendance records

### Employee Module

-   Employee login
-   QR code-based attendance
-   View attendance history

## 📁 Project Structure

Employee_Management/
│
├── Admin/                  # Admin app
├── User/                   # Employee app
├── Employee_Management/    # Main project settings
├── templates/              # HTML templates
├── static/                 # CSS, JS files
├── media/                  # Uploaded images
├── qr_codes/               # Generated QR codes
├── db.sqlite3              # SQLite database
├── manage.py               # Django management file
└── venv/                   # Virtual environment


## ⚙️ Installation & Setup

### 1. Clone Repository

git clone
https://github.com/your-username/employee-management-system.git cd
Employee_Management

### 2. Create Virtual Environment

python -m venv venv

### 3. Activate Virtual Environment (Windows)

venv`\Scripts`{=tex}`\activate`{=tex}

### 4. Install Django

pip install django

### 5. Apply Migrations

python manage.py makemigrations python manage.py migrate

### 6. Create Superuser

python manage.py createsuperuser

### 7. Run Server

python manage.py runserver

Open browser: http://127.0.0.1:8000/

## 🔐 Admin Panel

http://127.0.0.1:8000/admin

## 🚀 Future Enhancements

-   MySQL / MongoDB support
-   REST API integration
-   Mobile app
-   Cloud deployment

## 👨‍💻 Developer

Mahesh\
MCA -- Master of Computer Applications

## 📜 License

Educational use only.
