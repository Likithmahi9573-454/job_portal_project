from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Regexp

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(3, 25)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    mobile = StringField('Mobile Number', validators=[
        DataRequired(),
        Length(10, 15),
        Regexp(r'^\+?\d{10,15}$', message="Enter a valid mobile number.")
    ])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    role = SelectField('Register as', choices=[
        ('seeker', 'Job Seeker'),
        ('employer', 'Employer')
    ], validators=[DataRequired()])
    submit = SubmitField('Register')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class JobForm(FlaskForm):
    job_name = StringField('Job Title', validators=[DataRequired()])
    role = StringField('Role', validators=[DataRequired()])
    company = StringField('Company', validators=[DataRequired()])
    package = StringField('Package', validators=[DataRequired()])
    location = StringField('Location')
    responsibilities = TextAreaField('Responsibilities')
    skills = TextAreaField('Skills')
    experience = StringField('Experience')
    description = TextAreaField('Job Description')
    submit = SubmitField('Post Job')

class ApplyForm(FlaskForm):
    submit = SubmitField('Apply for this Job')
