import re
from datetime import date, datetime

from app.models import Appointment


PHONE_PATTERN = re.compile(r"^\+?[0-9()\-\s]{8,20}$")


def normalize_phone(value):
    return re.sub(r"[^0-9+]", "", value.strip()) if value else ""


def is_valid_phone(value):
    normalized = normalize_phone(value)
    return bool(normalized) and PHONE_PATTERN.fullmatch(normalized) is not None and len(normalized) >= 8


def is_slot_available(service_id, appointment_date, appointment_time, exclude_booking_id=None):
    if isinstance(appointment_date, str):
        appointment_date = datetime.strptime(appointment_date, "%Y-%m-%d").date()

    query = Appointment.query.filter(
        Appointment.appointment_date == appointment_date,
        Appointment.appointment_time == appointment_time,
        Appointment.status == "Confirmed",
    )

    if exclude_booking_id:
        query = query.filter(Appointment.id != exclude_booking_id)

    return query.count() == 0


def validate_date_and_time(appointment_date, appointment_time):
    try:
        parsed_date = date.fromisoformat(str(appointment_date))
    except ValueError:
        return False, "Please choose a valid appointment date."

    today = date.today()
    if parsed_date < today:
        return False, "Appointments cannot be scheduled for past dates."

    try:
        datetime.strptime(str(appointment_time), "%H:%M")
    except ValueError:
        return False, "Please choose a valid appointment time in HH:MM format."

    return True, ""
