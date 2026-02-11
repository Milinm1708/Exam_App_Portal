# ExamApp Portal - How to Run

## Prerequisites
- Python 3.9+ installed
- MySQL Server installed and running
- pip (Python package manager)

---

## STEP 1: Extract the ZIP File
Extract `ExamAppPortal.zip` to your desired location.
```
ExamAppPortal/
├── manage.py
├── requirements.txt
├── setup_database.sql
├── HOW_TO_RUN.md
├── ExamAppPortal/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── Exam/
    ├── models.py
    ├── views.py
    ├── urls.py
    └── templates/
```

---

## STEP 2: Create MySQL Database

Open MySQL command line or MySQL Workbench and run:
```sql
CREATE DATABASE examappdb1298 CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

---

## STEP 3: Configure Database in settings.py

Open `ExamAppPortal/settings.py` and update the DATABASES section:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'examappdb1298',    # Your database name
        'USER': 'root',             # Your MySQL username
        'PASSWORD': 'your_password', # Your MySQL password
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

> **Tip:** For quick testing without MySQL, uncomment the SQLite section in settings.py

---

## STEP 4: Create Virtual Environment (Recommended)

```bash
# Navigate to project folder
cd ExamAppPortal

# Create virtual environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Mac/Linux
source venv/bin/activate
```

---

## STEP 5: Install Dependencies

```bash
pip install -r requirements.txt
```

If `mysqlclient` fails to install, try PyMySQL instead:
```bash
pip install PyMySQL
```
Then add this at the top of `ExamAppPortal/__init__.py`:
```python
import pymysql
pymysql.install_as_MySQLdb()
```

---

## STEP 6: Run Django Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```
This will create all database tables automatically.

---

## STEP 7: Create Superuser (for Admin Panel)

```bash
python manage.py createsuperuser
```
Follow the prompts to set username, email, and password.

---

## STEP 8: Start the Development Server

```bash
python manage.py runserver
```

---

## STEP 9: Open in Browser

| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/ | Home Dashboard |
| http://127.0.0.1:8000/admin/ | Django Admin |
| http://127.0.0.1:8000/question/all/ | All Questions |
| http://127.0.0.1:8000/question/add/ | Add Question |
| http://127.0.0.1:8000/question/curd/ | Question CURD |
| http://127.0.0.1:8000/student/all/ | All Students |
| http://127.0.0.1:8000/student/add/ | Add Student |
| http://127.0.0.1:8000/student/curd/ | Student CURD |
| http://127.0.0.1:8000/login/ | Student Login / Start Exam |
| http://127.0.0.1:8000/results/ | View All Results |

---

## How to Use the Application

### Admin Workflow:
1. Open `http://127.0.0.1:8000/`
2. Add Questions → `/question/add/` (set subject, options, correct answer)
3. Register Students → `/student/add/`

### Student Exam Workflow:
1. Go to `http://127.0.0.1:8000/login/`
2. Login with username & password
3. Select a subject
4. Answer questions one by one
5. Click Submit to see score and review

---

## Troubleshooting

**Error: "No module named django"**
→ Run: `pip install django`

**Error: "Can't connect to MySQL server"**
→ Make sure MySQL is running: `net start mysql` (Windows) or `sudo service mysql start` (Linux)

**Error: "Access denied for user root"**
→ Check your MySQL username/password in settings.py

**Error: "Table doesn't exist"**
→ Run: `python manage.py migrate`

**Error: "Port 8000 already in use"**
→ Run on a different port: `python manage.py runserver 8080`

---

## Project Structure

```
ExamAppPortal/
├── Exam/
│   ├── models.py          ← Database models (Questions, Student_info, Result)
│   ├── views.py           ← All view functions
│   ├── urls.py            ← URL patterns
│   ├── admin.py           ← Admin panel config
│   └── templates/
│       ├── base.html      ← Base template with sidebar
│       ├── home.html      ← Dashboard
│       ├── Question/      ← Question templates
│       ├── Student/       ← Student templates
│       └── Result/        ← Exam & result templates
├── ExamAppPortal/
│   ├── settings.py        ← Project configuration
│   └── urls.py            ← Root URL config
├── manage.py
├── requirements.txt
└── setup_database.sql
```

---

## Technology Stack
- **Backend:** Python, Django 4.2
- **Database:** MySQL
- **Frontend:** HTML5, CSS3, Bootstrap 5, Bootstrap Icons
- **Session:** Django Sessions (for exam state)
