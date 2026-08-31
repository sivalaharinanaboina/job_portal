# JobBridge — Job Portal System

A full working implementation of the Job Portal DPR: Python Flask + MySQL (SQLAlchemy ORM),
with role-based access for **Job Seekers**, **Employers**, and an **Administrator**.

## Features (matches the DPR modules)

- **Auth**: registration (seeker/employer), login, logout, hashed passwords (Werkzeug).
- **Job Seeker**: profile with skills/education, resume upload (PDF/DOC/DOCX), job search
  with keyword/location/type filters, an **Apply Now** form (resume + cover letter) with
  duplicate-application prevention, save jobs for later, and a **My Applications** page
  showing history and live status.
- **Employer**: company profile, post/edit/delete jobs, view applicants per job, an
  **Application Details** page (resume, cover letter, candidate info), and status updates
  (Pending → Shortlisted → Selected, or Pending → Rejected).
- **Admin**: dashboard with system stats, manage job seekers, manage employers, manage/close/delete
  job postings, view all applications.
- Role-based route protection, parameterized queries via SQLAlchemy (SQL-injection safe),
  file-type/size validated resume uploads.

## Project Structure

```
job_portal/
├── app.py                 # App factory, entry point, seeds a default admin
├── config.py               # DB / upload configuration (SQLite by default, MySQL-ready)
├── extensions.py            # db, login_manager instances
├── models.py                # User, JobSeeker, Company, Job, Application, SavedJob
├── decorators.py             # role_required() access-control decorator
├── requirements.txt
├── routes/
│   ├── auth.py               # register / login / logout
│   ├── seeker.py              # profile, browse/apply, applications, saved jobs
│   ├── employer.py             # company profile, job CRUD, applicants, status updates
│   └── admin.py                # dashboard, manage users/employers/jobs/applications
├── templates/                  # Jinja2 + Bootstrap 5 templates
└── static/
    ├── css/style.css            # custom theme
    └── uploads/resumes/          # uploaded resume files
```

## Setup

1. **Install dependencies** (Python 3.9+):
   ```bash
   pip install -r requirements.txt
   ```

2. **Run with SQLite (zero setup, default)** — good for quickly trying the app:
   ```bash
   python app.py
   ```
   This creates `job_portal.db` in the project folder automatically and seeds a default
   admin account: **admin@jobportal.com / Admin@123**.

3. **Run with MySQL** (as specified in the DPR):
   - Create a database: `CREATE DATABASE job_portal;`
   - Set environment variables before running (edit values for your setup):
     ```bash
     export USE_MYSQL=1
     export MYSQL_USER=root
     export MYSQL_PASSWORD=yourpassword
     export MYSQL_HOST=localhost
     export MYSQL_PORT=3306
     export MYSQL_DB=job_portal
     python app.py
     ```
   - Tables are created automatically on first run via `db.create_all()`.

4. Open **http://127.0.0.1:5000** in your browser.

## Database Schema (matches DPR §11)

| Table          | Key fields                                                        |
|----------------|---------------------------------------------------------------------|
| users          | id, name, email, password (hashed), role                          |
| job_seekers    | id, user_id (FK), phone, skills, education, resume_path            |
| companies      | id, employer_id (FK → users), company_name, description, website, location |
| jobs           | id, company_id (FK), title, description, location, salary, job_type, is_active |
| applications   | id, job_id (FK), seeker_id (FK), resume, cover_letter, status, applied_at |
| saved_jobs     | id, seeker_id (FK), job_id (FK)                                    |

## Notes

- Change `SECRET_KEY` via the `SECRET_KEY` environment variable before deploying.
- Resume uploads are capped at 5 MB and restricted to PDF/DOC/DOCX.
- To reset the SQLite database, just delete `job_portal.db` and restart the app.
- For production, run behind a WSGI server (e.g. `gunicorn app:app`) and disable `debug=True`.

## Future Enhancements (per DPR §20)

AI-based job recommendations, resume screening, email/SMS notifications, interview
scheduling, employer analytics, and a mobile app — the current codebase is structured
(blueprints + SQLAlchemy models) to make these additions straightforward.
