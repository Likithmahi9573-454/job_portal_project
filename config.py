import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = '3a5c2173fb3495608f73768a20861ecb'  # Change or load securely for production
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, 'jobportal.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
