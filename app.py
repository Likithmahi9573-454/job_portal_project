import os
from flask import Flask, render_template, redirect, url_for, flash, request, abort
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

from config import Config
from models import db, User, Job, Application
from forms import RegistrationForm, LoginForm, JobForm, ApplyForm
from sample_data import insert_sample_jobs, insert_admin_user

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login'

# Create tables and insert sample data inside app context
with app.app_context():
    db.create_all()
    insert_sample_jobs()
    insert_admin_user()

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Decorator for role-based access control
def role_required(role_name):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not current_user.is_authenticated or current_user.role != role_name:
                abort(403)
            return fn(*args, **kwargs)
        return wrapper
    return decorator

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    form = RegistrationForm()
    if form.validate_on_submit():
        if User.query.filter_by(email=form.email.data).first():
            flash('Email already exists. Please login instead.', 'warning')
            return redirect(url_for('login'))
        new_user = User(
            username=form.username.data,
            email=form.email.data,
            mobile=form.mobile.data,
            password=generate_password_hash(form.password.data),
            role=form.role.data
        )
        db.session.add(new_user)
        db.session.commit()
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            flash(f'Welcome {user.username}!', 'success')
            return redirect(request.args.get('next') or url_for('dashboard'))
        else:
            flash('Invalid email or password', 'danger')
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    if current_user.role == 'admin':
        users = User.query.all()
        jobs = Job.query.all()
        applications = Application.query.all()
        return render_template('admin_dashboard.html', users=users, jobs=jobs, applications=applications)
    elif current_user.role == 'employer':
        jobs = Job.query.filter_by(employer_id=current_user.id).all()
        return render_template('employer_dashboard.html', jobs=jobs)
    else:  # seeker
        jobs = Job.query.all()
        applications = Application.query.filter_by(user_id=current_user.id).all()
        applied_job_ids = [app.job_id for app in applications]
        return render_template('seeker_dashboard.html', jobs=jobs, applied_job_ids=applied_job_ids)

@app.route('/jobs')
@login_required
def jobs():
    location = request.args.get('location', type=str)
    role = request.args.get('role', type=str)
    company = request.args.get('company', type=str)
    query = Job.query

    if location:
        query = query.filter(Job.location.ilike(f'%{location}%'))
    if role:
        query = query.filter(Job.role.ilike(f'%{role}%'))
    if company:
        query = query.filter(Job.company.ilike(f'%{company}%'))

    jobs = query.order_by(Job.posted_at.desc()).all()
    return render_template('job_list.html', jobs=jobs)

@app.route('/job/create', methods=['GET', 'POST'])
@login_required
@role_required('employer')
def create_job():
    form = JobForm()
    if form.validate_on_submit():
        job = Job(
            job_name=form.job_name.data,
            role=form.role.data,
            company=form.company.data,
            package=form.package.data,
            location=form.location.data,
            responsibilities=form.responsibilities.data,
            skills=form.skills.data,
            experience=form.experience.data,
            description=form.description.data,
            employer_id=current_user.id
        )
        db.session.add(job)
        db.session.commit()
        flash('Job posted successfully.', 'success')
        return redirect(url_for('dashboard'))
    return render_template('create_job.html', form=form)

@app.route('/job/<int:job_id>', methods=['GET', 'POST'])
@login_required
def job_detail(job_id):
    job = Job.query.get_or_404(job_id)
    form = ApplyForm()
    already_applied = Application.query.filter_by(user_id=current_user.id, job_id=job_id).first()

    if form.validate_on_submit():
        if current_user.role != 'seeker':
            flash('Only Job Seekers can apply.', 'warning')
            return redirect(url_for('job_detail', job_id=job_id))
        if already_applied:
            flash('You have already applied for this job.', 'info')
            return redirect(url_for('job_detail', job_id=job_id))
        application = Application(user_id=current_user.id, job_id=job_id)
        db.session.add(application)
        db.session.commit()
        flash('Application submitted!', 'success')
        return redirect(url_for('applied'))

    return render_template('job_detail.html', job=job, form=form, already_applied=already_applied)

@app.route('/applied')
@login_required
def applied():
    return render_template('applied.html')

@app.route('/admin/delete_user/<int:user_id>', methods=['POST'])
@login_required
@role_required('admin')
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.role == 'admin':
        flash('Cannot delete admin user.', 'danger')
    else:
        db.session.delete(user)
        db.session.commit()
        flash('User deleted successfully.', 'success')
    return redirect(url_for('dashboard'))

@app.errorhandler(403)
def forbidden(error):
    return render_template('403.html'), 403

@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)
