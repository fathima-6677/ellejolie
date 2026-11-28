from datetime import datetime

from flask import current_app
from werkzeug.security import generate_password_hash

from app.extensions import db
from app.models import Appointment, GalleryItem, Offer, Service, User


def seed_database():
    if not Service.query.first():
        services = [
            Service(
                name="Hair Studio",
                description="Haircuts, styling, colouring and nourishing treatments tailored to your look.",
                price=399,
                duration_minutes=60,
                category="Hair",
                image_url="https://images.unsplash.com/photo-1560869713-7d0a29430803?auto=format&fit=crop&w=900&q=80",
            ),
            Service(
                name="Skin & Facials",
                description="Clean, bright and relaxing skincare rituals for a fresh, healthy glow.",
                price=499,
                duration_minutes=45,
                category="Skin",
                image_url="https://images.unsplash.com/photo-1570172619644-dfd03ed5d881?auto=format&fit=crop&w=900&q=80",
            ),
            Service(
                name="Nail Lounge",
                description="Manicures and pedicures with polished finishing touches and long-lasting care.",
                price=299,
                duration_minutes=45,
                category="Nails",
                image_url="https://images.unsplash.com/photo-1604654894610-df63bc536371?auto=format&fit=crop&w=900&q=80",
            ),
            Service(
                name="Makeup & Glam",
                description="Occasion-ready makeup and styling that makes you feel camera-ready.",
                price=999,
                duration_minutes=90,
                category="Beauty",
                image_url="https://images.unsplash.com/photo-1522337360788-8b13dee7a37e?auto=format&fit=crop&w=900&q=80",
            ),
            Service(
                name="Men's Grooming",
                description="Sharp haircuts, beard care and polished grooming for everyday confidence.",
                price=199,
                duration_minutes=30,
                category="Grooming",
                image_url="https://images.unsplash.com/photo-1503951914875-452162b0f3f1?auto=format&fit=crop&w=900&q=80",
            ),
            Service(
                name="Bridal & Occasion",
                description="Thoughtful beauty preparation for weddings, celebrations and beautiful memories.",
                price=0,
                duration_minutes=120,
                category="Bridal",
                image_url="https://images.unsplash.com/photo-1516975080664-ed2fc6a32937?auto=format&fit=crop&w=900&q=80",
            ),
        ]
        db.session.add_all(services)

    if not Offer.query.first():
        offers = [
            Offer(
                title="Glow Ritual Bundle",
                description="A soothing facial with a hair refresh and complimentary finishing spray.",
                discount_text="Save 15%",
                image_url="https://images.unsplash.com/photo-1522337360788-8b13dee7a37e?auto=format&fit=crop&w=1200&q=85",
            ),
            Offer(
                title="Weekend Self-Care",
                description="Book two essential services and enjoy a discounted combined rate.",
                discount_text="2-for-1 add-on",
                image_url="https://images.unsplash.com/photo-1570172619644-dfd03ed5d881?auto=format&fit=crop&w=1200&q=85",
            ),
            Offer(
                title="Bridal Prep Offer",
                description="Signature bridal grooming and styling packages designed for your big day.",
                discount_text="Custom pricing",
                image_url="https://images.unsplash.com/photo-1516975080664-ed2fc6a32937?auto=format&fit=crop&w=1200&q=85",
            ),
        ]
        db.session.add_all(offers)

    local_gallery_urls = [
        "/static/gallery/img1.jpg.jpg",
        "/static/gallery/img2.jpg.png",
        "/static/gallery/img3.jpg.png",
        "/static/gallery/img4.jpg.jpg",
        "/static/gallery/img5.jpg.jpg",
        "/static/gallery/img6.jpg.jpg",
    ]

    GalleryItem.query.delete()
    gallery_items = [
        GalleryItem(
            title="Salon styling",
            caption="Hair artistry and detail",
            image_url=local_gallery_urls[0],
            sort_order=1,
        ),
        GalleryItem(
            title="Beauty portrait",
            caption="Fresh glow and confidence",
            image_url=local_gallery_urls[1],
            sort_order=2,
        ),
        GalleryItem(
            title="Nail art",
            caption="Polished details",
            image_url=local_gallery_urls[2],
            sort_order=3,
        ),
        GalleryItem(
            title="Signature glow",
            caption="A polished moment of confidence",
            image_url=local_gallery_urls[3],
            sort_order=4,
        ),
        GalleryItem(
            title="Hair styling",
            caption="Clean lines and soft texture",
            image_url=local_gallery_urls[4],
            sort_order=5,
        ),
        GalleryItem(
            title="Luxury finish",
            caption="Detailing that feels special",
            image_url=local_gallery_urls[5],
            sort_order=6,
        ),
    ]
    db.session.add_all(gallery_items)

    seed_admin_account()
    db.session.commit()


def seed_admin_account():
    username = current_app.config.get("ADMIN_USERNAME", "admin")
    password = current_app.config.get("ADMIN_PASSWORD", "admin123")
    user = User.query.filter_by(username=username).first()

    if user is None:
        user = User(username=username, password_hash=generate_password_hash(password))
        db.session.add(user)
        db.session.commit()
        return username, True

    return username, False
