from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'user'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    mobile = db.Column(db.String(20), nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False, index=True)  # 'seeker', 'employer', 'admin'

    applications = db.relationship('Application', backref='applicant', lazy='dynamic')
    jobs = db.relationship('Job', backref='employer_user', lazy='dynamic', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<User {self.username} ({self.role})>'

class Job(db.Model):
    __tablename__ = 'job'

    id = db.Column(db.Integer, primary_key=True)
    job_name = db.Column(db.String(150), nullable=False)
    role = db.Column(db.String(100), nullable=False, index=True)
    company = db.Column(db.String(100), nullable=False, index=True)
    package = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), index=True)
    responsibilities = db.Column(db.Text)
    skills = db.Column(db.Text)
    experience = db.Column(db.String(100))
    description = db.Column(db.Text)
    posted_at = db.Column(db.DateTime, default=datetime.utcnow)
    employer_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)

    applications = db.relationship('Application', backref='job', lazy='dynamic', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Job {self.job_name} at {self.company}>'

class Application(db.Model):
    __tablename__ = 'application'

    id = db.Column(db.Integer, primary_key=True)
    applied_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('job.id'), nullable=False)

    def __repr__(self):
        return f'<Application user_id={self.user_id} job_id={self.job_id}>'
