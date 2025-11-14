# config.py
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    DATABASE = os.path.join(BASE_DIR, 'grocery.db')
    SECRET_KEY = 'your_secret_key'
