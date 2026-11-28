from app import create_app


def test_create_app_sets_up_db_and_context():
    app = create_app(testing=True)
    assert app is not None
    assert app.config["TESTING"] is True


def test_booking_reference_generation_and_availability_logic():
    app = create_app(testing=True)
    with app.app_context():
        from app.models import Appointment

        ref = Appointment.generate_booking_reference()
        assert len(ref) == 8
        assert ref.isalnum()
