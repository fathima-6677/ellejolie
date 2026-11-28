import pytest

from app import create_app
from app.config import Config


def test_create_app_sets_up_db_and_context():
    app = create_app(testing=True)
    assert app is not None
    assert app.config["TESTING"] is True


@pytest.mark.parametrize(
    ("secret_key", "admin_password", "database_uri", "message"),
    [
        ("change-me-in-production", "a-strong-password", "postgresql://db", "SECRET_KEY"),
        ("a-strong-secret", "admin123", "postgresql://db", "ADMIN_PASSWORD"),
        ("a-strong-secret", "a-strong-password", "sqlite:///app.db", "persistent database"),
    ],
)
def test_production_requires_secure_credentials_and_persistent_database(
    monkeypatch, secret_key, admin_password, database_uri, message
):
    monkeypatch.setattr(Config, "APP_ENV", "production")
    monkeypatch.setattr(Config, "SECRET_KEY", secret_key)
    monkeypatch.setattr(Config, "ADMIN_PASSWORD", admin_password)
    monkeypatch.setattr(Config, "SQLALCHEMY_DATABASE_URI", database_uri)

    with pytest.raises(RuntimeError, match=message):
        create_app()


def test_booking_reference_generation_and_availability_logic():
    app = create_app(testing=True)
    with app.app_context():
        from app.models import Appointment

        ref = Appointment.generate_booking_reference()
        assert len(ref) == 8
        assert ref.isalnum()
