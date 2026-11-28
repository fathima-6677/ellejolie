from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user
from sqlalchemy import or_
from werkzeug.security import check_password_hash

from app.extensions import db
from app.models import Appointment, Service, User

admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for("admin.dashboard"))
        flash("Invalid username or password.", "error")
    return render_template("admin/login.html")


@admin_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "success")
    return redirect(url_for("admin.login"))


@admin_bp.route("/")
@admin_bp.route("/dashboard")
@login_required
def dashboard():
    search_term = request.args.get("q", "").strip()
    date_filter = request.args.get("date", "")
    status_filter = request.args.get("status", "")
    sort_order = request.args.get("sort", "newest")

    query = Appointment.query
    if search_term:
        query = query.filter(
            or_(
                Appointment.customer_name.ilike(f"%{search_term}%"),
                Appointment.phone_number.ilike(f"%{search_term}%"),
            )
        )
    if date_filter:
        query = query.filter(Appointment.appointment_date == date_filter)
    if status_filter:
        query = query.filter(Appointment.status == status_filter)
    if sort_order == "oldest":
        query = query.order_by(Appointment.created_at.asc())
    else:
        query = query.order_by(Appointment.created_at.desc())

    appointments = query.all()
    stats = {
        "total": Appointment.query.count(),
        "pending": Appointment.query.filter_by(status="Pending").count(),
        "confirmed": Appointment.query.filter_by(status="Confirmed").count(),
        "completed": Appointment.query.filter_by(status="Completed").count(),
        "cancelled": Appointment.query.filter_by(status="Cancelled").count(),
        "services": Service.query.filter_by(is_active=True).count(),
    }

    return render_template(
        "admin/dashboard.html",
        appointments=appointments,
        stats=stats,
        current_user=current_user,
        search_term=search_term,
        date_filter=date_filter,
        status_filter=status_filter,
        sort_order=sort_order,
        statuses=["Pending", "Confirmed", "Completed", "Cancelled"],
    )


@admin_bp.route("/bookings/<int:booking_id>")
@login_required
def booking_detail(booking_id):
    booking = Appointment.query.get_or_404(booking_id)
    return render_template("admin/detail.html", booking=booking)


@admin_bp.route("/bookings/<int:booking_id>/status", methods=["POST"])
@login_required
def update_booking_status(booking_id):
    booking = Appointment.query.get_or_404(booking_id)
    new_status = request.form.get("status", "").strip()
    if new_status not in Appointment.VALID_STATUSES:
        flash("Invalid status selected.", "error")
        return redirect(url_for("admin.dashboard"))

    booking.status = new_status
    booking.updated_at = datetime.utcnow()
    db.session.commit()
    flash(f"Booking {booking.booking_reference} updated to {new_status}.", "success")
    return redirect(url_for("admin.dashboard"))


@admin_bp.route("/bookings/<int:booking_id>/delete", methods=["POST"])
@login_required
def delete_booking(booking_id):
    booking = Appointment.query.get_or_404(booking_id)
    db.session.delete(booking)
    db.session.commit()
    flash(f"Booking {booking.booking_reference} deleted.", "success")
    return redirect(url_for("admin.dashboard"))
