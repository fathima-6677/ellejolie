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
- For local development, the default credentials are `admin` / `admin123`. Set `ADMIN_USERNAME` and `ADMIN_PASSWORD` in `.env` to change them. Never use the defaults in production.

## Deploy to Render

The included `render.yaml` defines a paid web service and a persistent PostgreSQL database. At current entry-level pricing, these resources cost about **US$13/month**, before taxes or additional storage; confirm current pricing in Render before creating them.

1. Push this repository to GitHub and sign in to [Render](https://dashboard.render.com/).
2. Select **New > Blueprint**, connect `fathima-6677/ellejolie`, and choose the `main` branch.
3. Review the services and prices. Enter a strong `ADMIN_PASSWORD` when prompted, then confirm creation to start deployment and billing.
4. Once the deploy succeeds, open the service URL and visit `/admin/login`.

Render generates `SECRET_KEY` and provisions PostgreSQL. Production startup rejects placeholder credentials and SQLite, so booking data is stored in the persistent database. Free Render services and databases are not suitable for live booking data.

## Notes

- The current app uses the existing HTML/CSS layout and adds real backend functionality without redesigning the original interface.
- The booking logic protects against duplicate confirmed time slots for the same service slot.
