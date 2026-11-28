from datetime import datetime

from flask import Blueprint, jsonify, request
from werkzeug.exceptions import BadRequest

from app.extensions import db
from app.models import Appointment, Service
from app.utils import is_slot_available, is_valid_phone, validate_date_and_time

api_bp = Blueprint("api", __name__)


@api_bp.route("/health")
def health():
    return jsonify({"status": "ok"})


@api_bp.route("/services")
def services():
    services = Service.query.filter_by(is_active=True).order_by(Service.name.asc()).all()
    return jsonify({"services": [service.to_public_dict() for service in services]})


@api_bp.route("/bookings", methods=["POST"])
def create_booking():
    try:
        payload = request.get_json(silent=True)
        if payload is None:
            payload = request.form.to_dict()
    except BadRequest:
        payload = request.form.to_dict()

    if not payload:
        return jsonify({"success": False, "message": "No booking data provided."}), 400

    name = (payload.get("name") or "").strip()
    phone = (payload.get("phone") or payload.get("mobile") or "").strip()
    email = (payload.get("email") or "").strip() or None
    service_id_value = payload.get("service_id")
    service_name = (payload.get("service") or "").strip()
    appointment_date = (payload.get("appointment_date") or payload.get("date") or "").strip()
    appointment_time = (payload.get("appointment_time") or payload.get("time") or "").strip()
    notes = (payload.get("notes") or payload.get("message") or "").strip()

    if not name or not phone or not appointment_date or not appointment_time:
        return jsonify({"success": False, "message": "Please fill in all required booking details."}), 400

    if not is_valid_phone(phone):
        return jsonify({"success": False, "message": "Please enter a valid phone number."}), 400

    if service_id_value is not None and str(service_id_value).strip() != "":
        try:
            service = Service.query.get(int(service_id_value))
        except (TypeError, ValueError):
            service = None
    else:
        service = Service.query.filter_by(name=service_name, is_active=True).first()

    if not service or not service.is_active:
        return jsonify({"success": False, "message": "Please choose a valid active service."}), 400

    valid, date_error = validate_date_and_time(appointment_date, appointment_time)
    if not valid:
        return jsonify({"success": False, "message": date_error}), 400

    if not is_slot_available(service.id, appointment_date, appointment_time):
        return jsonify({"success": False, "message": "This time slot is already booked. Please choose another time."}), 409

    reference = Appointment.generate_booking_reference()
    booking = Appointment(
        booking_reference=reference,
        customer_name=name,
        phone_number=phone,
        email=email,
        service_id=service.id,
        appointment_date=datetime.strptime(appointment_date, "%Y-%m-%d").date(),
        appointment_time=appointment_time,
        notes=notes,
        status="Pending",
    )

    db.session.add(booking)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Your appointment request has been received.",
        "booking_reference": booking.booking_reference,
        "status": booking.status,
    }), 201
