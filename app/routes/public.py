from flask import Blueprint, render_template

from app.models import GalleryItem, Offer, Service

public_bp = Blueprint("public", __name__)


@public_bp.route("/")
def index():
    services = Service.query.filter_by(is_active=True).order_by(Service.price.asc()).all()
    offers = Offer.query.filter_by(is_active=True).order_by(Offer.created_at.desc()).all()
    gallery = GalleryItem.query.filter_by(is_active=True).order_by(GalleryItem.sort_order.asc()).all()
    return render_template(
        "index.html",
        services=services,
        offers=offers,
        gallery=gallery,
    )
