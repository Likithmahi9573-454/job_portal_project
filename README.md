```markdown
# Job Portal Web Application

A full-featured **Job Portal** web app built with Flask, supporting Job Seekers, Employers, and Admin roles.

---

## Features

- User registration and login with role-based access control (Admin, Employer, Seeker).
- Job listings with filters (location, role, company).
- Employers can post jobs and manage their listings.
- Job Seekers can browse and apply for jobs.
- Admin dashboard to manage users, jobs, and applications.
- Password hashing and secure authentication.
- Sample job data and default admin user included.

---

## Tech Stack

- Python 3.x
- Flask
- Flask-Login
- Flask-WTF
- Flask-SQLAlchemy
- Bootstrap 4 for frontend UI
- SQLite as default database

---

## Setup Instructions

### Prerequisites

- Python 3.x installed
- Virtual environment (recommended)
- Git (optional, for version control)

### Steps to run locally

1. **Clone or download the project**

2. **Create and activate a virtual environment**

   On **Windows**:

   ```
   python -m venv venv
   venv\Scripts\activate
   ```

   On **macOS/Linux**:

   ```
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```
   pip install -r requirements.txt
   ```

4. **Initialize the database and insert sample data**

   Run the app once to create the SQLite database and insert the admin user and sample jobs:

   ```
   python app.py
   ```

5. **Visit the web app**

   Open your browser and navigate to:

   ```
   http://127.0.0.1:5000/
   ```

---

## Default Admin Credentials

- **Email:** admin@example.com
- **Password:** adminpass

> **Important:** Change the admin password immediately after first login for security.

---

## Usage

- Register as a Job Seeker or Employer.
- Employers can post new jobs from their dashboard.
- Job Seekers can browse and apply for jobs.
- Admin can view all users, jobs, and applications and manage users.

---

## Deployment

- For production, consider switching to a more robust database like PostgreSQL.
- Use environment variables for sensitive config like `SECRET_KEY`.
- Use platforms like Render, Railway, or Heroku to deploy your Flask app live.

---

## Contribution

Feel free to fork this repository and submit pull requests for improvements.

---

## License

This project is open-source and free to use.

---

## Contact

For questions or help, please reach out.

---

Thank you for using the Job Portal Web Application!
```