from pathlib import Path

from dotenv import load_dotenv
from flask import Flask

from app.config import Config
from app.extensions import db, login_manager
from app.models import User
from app.routes.admin import admin_bp
from app.routes.api import api_bp
from app.routes.public import public_bp
from app.seed import seed_database


load_dotenv(Path(__file__).resolve().parent.parent / ".env")


def create_app(testing: bool = False):
    app = Flask(
        __name__,
        template_folder=str(Path(__file__).resolve().parent.parent / "templates"),
        static_folder=str(Path(__file__).resolve().parent.parent / "static"),
    )
    app.config.from_object(Config)

    if app.config["APP_ENV"] == "production":
        if not app.config["SECRET_KEY"] or app.config["SECRET_KEY"] == "change-me-in-production":
            raise RuntimeError("Set a unique SECRET_KEY before running in production.")
        if not app.config["ADMIN_PASSWORD"] or app.config["ADMIN_PASSWORD"] == "admin123":
            raise RuntimeError("Set a unique ADMIN_PASSWORD before running in production.")
        if app.config["SQLALCHEMY_DATABASE_URI"].startswith("sqlite:"):
            raise RuntimeError("Configure a persistent database before running in production.")

    if testing:
        app.config["TESTING"] = True
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        app.config["WTF_CSRF_ENABLED"] = False

    login_manager.init_app(app)
    login_manager.login_view = "admin.login"
    login_manager.login_message = "Please log in to access the admin dashboard."

    db.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    app.register_blueprint(public_bp)
    app.register_blueprint(api_bp, url_prefix="/api")
    app.register_blueprint(admin_bp, url_prefix="/admin")

    with app.app_context():
        db.create_all()
        seed_database()

    @app.cli.command("seed-admin")
    def seed_admin_cmd():
        from app.seed import seed_admin_account

        username, created = seed_admin_account()
        if created:
            print(f"Admin account created for: {username}")
        else:
            print(f"Admin account verified for: {username}")

    return app
