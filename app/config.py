import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class Config:
    APP_ENV = os.getenv("APP_ENV", "development").lower()
    SECRET_KEY = os.getenv("SECRET_KEY", "change-me-in-production")

    database_url = os.getenv("DATABASE_URL")
    if database_url and database_url.startswith("sqlite:///"):
        sqlite_path = database_url.replace("sqlite:///", "", 1)
        if not os.path.isabs(sqlite_path):
            sqlite_path = str((BASE_DIR / sqlite_path).resolve())
            database_url = f"sqlite:///{sqlite_path}"
    elif not database_url:
        db_path = BASE_DIR / "instance" / "elle_jolie.db"
        db_path.parent.mkdir(parents=True, exist_ok=True)
        database_url = f"sqlite:///{db_path}"
    elif database_url.startswith("postgres://"):
        database_url = database_url.replace("postgres://", "postgresql+psycopg://", 1)
    elif database_url.startswith("postgresql://"):
        database_url = database_url.replace("postgresql://", "postgresql+psycopg://", 1)

    SQLALCHEMY_DATABASE_URI = database_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SECURE = APP_ENV == "production"

    BUSINESS_NAME = "ELLE JOLIE"
    TAGLINE = "Beauty, Beyond Ordinary."
    CONTACT_PHONE = os.getenv("CONTACT_PHONE", "+91 98765 43210")
    CONTACT_EMAIL = os.getenv("CONTACT_EMAIL", "hello@ellejoliebeauty.com")
    ADDRESS = os.getenv("BUSINESS_ADDRESS", "Tambaram, Chennai, Tamil Nadu")
    OPENING_HOURS = os.getenv("OPENING_HOURS", "10:00 AM – 9:00 PM")
    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")
    SITE_URL = os.getenv("SITE_URL", "http://127.0.0.1:5000")
