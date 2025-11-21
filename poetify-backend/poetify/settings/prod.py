from .base import *
import os 
from decouple import config

DEBUG = False
ALLOWED_HOSTS = ["yourdomain.com"]

# Production DB
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "HOST": os.getenv("DB_HOST"),
        "NAME": os.getenv("DB_NAME"),
        "USER": os.getenv("DB_USER"),
        "PASSWORD": os.getenv("DB_PASSWORD"),
    }
}
