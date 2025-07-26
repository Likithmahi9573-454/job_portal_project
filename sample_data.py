from models import Job, db, User
from werkzeug.security import generate_password_hash

def insert_sample_jobs():
    # Prevent duplicate insertion of sample jobs
    if Job.query.first():
        return

    jobs = [
        Job(
            job_name="Python Backend Developer",
            role="Backend Developer",
            company="Tech Solutions Ltd",
            package="10 LPA",
            location="Remote",
            responsibilities="Develop REST APIs and backend logic.",
            skills="Python, Flask, REST, SQL",
            experience="3+ years",
            description="Work on backend systems. Experience with Flask a must.",
        ),
        Job(
            job_name="Frontend React Engineer",
            role="Frontend Developer",
            company="Creative Minds Inc.",
            package="8 LPA",
            location="Bengaluru",
            responsibilities="Build and maintain UI components.",
            skills="JavaScript, React, CSS, HTML",
            experience="2+ years",
            description="Modern web app UI/UX engineering for SaaS products.",
        ),
        Job(
            job_name="Data Scientist",
            role="Data Analyst",
            company="Insight Analytics",
            package="12 LPA",
            location="Hyderabad",
            responsibilities="Data modeling, forecasting, and business analysis.",
            skills="Python, Pandas, Machine Learning, SQL",
            experience="3-5 years",
            description="Solve real-world problems with data science techniques.",
        ),
        Job(
            job_name="Android Mobile Developer",
            role="Mobile App Developer",
            company="Appify Mobile",
            package="9 LPA",
            location="Chennai",
            responsibilities="Build and maintain Android applications.",
            skills="Kotlin, Android Studio, APIs",
            experience="2+ years",
            description="Participate in mobile product design and implementation.",
        ),
        Job(
            job_name="Full Stack Engineer",
            role="Full Stack Developer",
            company="NextGen Tech",
            package="14 LPA",
            location="Delhi",
            responsibilities="Develop both client and server side.",
            skills="React, Node.js, Python, Docker",
            experience="4+ years",
            description="Handle end-to-end web application lifecycle.",
        ),
        Job(
            job_name="QA/Test Automation Engineer",
            role="QA Engineer",
            company="QualityCheck Labs",
            package="7 LPA",
            location="Pune",
            responsibilities="Develop and run automated test cases.",
            skills="Selenium, Python, CI/CD, API Testing",
            experience="2+ years",
            description="Implement quality processes and automation.",
        ),
        Job(
            job_name="UI/UX Designer",
            role="Designer",
            company="DesignPro",
            package="6 LPA",
            location="Mumbai",
            responsibilities="Wireframe, design, and prototype for web/apps.",
            skills="Figma, Adobe XD, UX Research",
            experience="1+ years",
            description="Deep understanding of modern design trends.",
        ),
        Job(
            job_name="DevOps Engineer",
            role="DevOps Specialist",
            company="CloudNet",
            package="11 LPA",
            location="Remote",
            responsibilities="CI/CD, server deployment, infra monitoring.",
            skills="AWS, Docker, Jenkins, Linux",
            experience="3+ years",
            description="Scalable cloud infra & automation for microservices.",
        ),
        Job(
            job_name="Business Analyst",
            role="Business Analyst",
            company="ConsultCorp",
            package="10 LPA",
            location="Kolkata",
            responsibilities="Requirements gathering, client coordination.",
            skills="Excel, SQL, Communication",
            experience="2-4 years",
            description="Bridge between business teams and IT delivery.",
        ),
        Job(
            job_name="Product Manager",
            role="Product Manager",
            company="Innovent",
            package="16 LPA",
            location="Delhi",
            responsibilities="Strategy, roadmaps, stakeholder management.",
            skills="Agile, Communication, Presentation",
            experience="4+ years",
            description="Lead successful product launches, cross-team engagement.",
        )
    ]

    db.session.bulk_save_objects(jobs)
    db.session.commit()

def insert_admin_user():
    # Insert default admin user if none exists
    if not User.query.filter_by(role='admin').first():
        admin = User(
            username='admin',
            email='admin@example.com',
            mobile='0000000000',
            password=generate_password_hash('adminpass'),  # Change this password on production!
            role='admin'
        )
        db.session.add(admin)
        db.session.commit()
