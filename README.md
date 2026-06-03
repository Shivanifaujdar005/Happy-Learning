# EduLearn — Student Learning Management System
Built with: HTML5, CSS3, JavaScript, Bootstrap 5, Python, Django, MySQL

---

## 🚀 HOW TO RUN

### Step 1 — Install Python & MySQL
Make sure Python 3.10+ and MySQL are installed on your PC.

### Step 2 — Create MySQL Database
Open MySQL Workbench or terminal and run:
```sql
CREATE DATABASE lms_db;
```

### Step 3 — Update Database Password
Open `lms/settings.py` and update:
```python
'PASSWORD': 'your_mysql_password',   ← change to your MySQL password
```

### Step 4 — Install Dependencies
Open terminal inside the project folder and run:
```
pip install django mysqlclient Pillow
```

### Step 5 — Run Migrations
```
python manage.py makemigrations
python manage.py migrate
```

### Step 6 — Create Admin (optional)
```
python manage.py createsuperuser
```

### Step 7 — Start Server
```
python manage.py runserver
```

### Step 8 — Open Browser
Go to: http://127.0.0.1:8000

---

## 📋 FEATURES
- Register as Student or Instructor
- Instructor: Create courses, add lessons, delete courses
- Student: Browse courses, enroll, track progress
- Dynamic dashboard per role
- Responsive Bootstrap 5 UI

## 🔗 URLS
| Page | URL |
|------|-----|
| Home / Courses | http://127.0.0.1:8000 |
| Dashboard | http://127.0.0.1:8000/dashboard/ |
| Register | http://127.0.0.1:8000/accounts/register/ |
| Login | http://127.0.0.1:8000/accounts/login/ |
| Admin | http://127.0.0.1:8000/admin/ |
