# ELLE JOLIE Salon Booking System

A full-stack Flask salon booking and admin management project built around the existing ELLE JOLIE frontend.

## Features

- Public salon landing page with service listings from the database
- Appointment booking form with validation and booking reference generation
- SQLite database with SQLAlchemy models
- Admin login and protected dashboard
- Booking search, filtering, and status management
- Seeded salon data and default admin account

## Quick start

1. Open a terminal in this folder.
2. Install dependencies:
   `python -m pip install -r requirements.txt`
3. Start the app:
   `python run.py`
4. Open: `http://127.0.0.1:5000`
5. Admin login:
   - Username: admin
   - Password: admin123

## Admin dashboard

- Visit `http://127.0.0.1:5000/admin/login`
- Use the default admin credentials or update them in the `.env` file.

## Notes

- The current app uses the existing HTML/CSS layout and adds real backend functionality without redesigning the original interface.
- The booking logic protects against duplicate confirmed time slots for the same service slot.
