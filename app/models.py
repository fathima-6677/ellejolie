import secrets
import string
from datetime import datetime

from flask_login import UserMixin

from app.extensions import db


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Service(db.Model):
    __tablename__ = "services"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    description = db.Column(db.Text, nullable=False)
    price = db.Column(db.Float, nullable=False, default=0.0)
    duration_minutes = db.Column(db.Integer, nullable=False, default=60)
    category = db.Column(db.String(80), default="Beauty")
    image_url = db.Column(db.String(255), nullable=True)
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    appointments = db.relationship("Appointment", backref="service_obj", lazy=True)

    def to_public_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": float(self.price),
            "duration_minutes": self.duration_minutes,
            "category": self.category,
            "image_url": self.image_url,
            "is_active": self.is_active,
        }


class Offer(db.Model):
    __tablename__ = "offers"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=False)
    discount_text = db.Column(db.String(120), nullable=True)
    image_url = db.Column(db.String(255), nullable=True)
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class GalleryItem(db.Model):
    __tablename__ = "gallery_items"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    caption = db.Column(db.String(255), nullable=True)
    image_url = db.Column(db.String(255), nullable=False)
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    sort_order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Appointment(db.Model):
    __tablename__ = "appointments"

    id = db.Column(db.Integer, primary_key=True)
    booking_reference = db.Column(db.String(20), unique=True, nullable=False, index=True)
    customer_name = db.Column(db.String(120), nullable=False)
    phone_number = db.Column(db.String(25), nullable=False)
    email = db.Column(db.String(120), nullable=True)
    service_id = db.Column(db.Integer, db.ForeignKey("services.id"), nullable=False)
    appointment_date = db.Column(db.Date, nullable=False)
    appointment_time = db.Column(db.String(20), nullable=False)
    notes = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(30), default="Pending", nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    VALID_STATUSES = ["Pending", "Confirmed", "Completed", "Cancelled"]

    @staticmethod
    def generate_booking_reference():
        alphabet = string.ascii_uppercase + string.digits
        while True:
            value = "".join(secrets.choice(alphabet) for _ in range(8))
            if not Appointment.query.filter_by(booking_reference=value).first():
                return value

    def to_public_dict(self):
        service = self.service_obj
        return {
            "id": self.id,
            "booking_reference": self.booking_reference,
            "customer_name": self.customer_name,
            "phone_number": self.phone_number,
            "email": self.email,
            "appointment_date": self.appointment_date.isoformat(),
            "appointment_time": self.appointment_time,
            "service": service.name if service else "Unknown service",
            "status": self.status,
            "notes": self.notes,
            "created_at": self.created_at.isoformat(),
        }
