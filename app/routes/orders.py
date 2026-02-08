from flask import Blueprint
from services.notifications import send_order_notification

orders_bp = Blueprint("orders", __name__)

@orders_bp.route("/create", methods=["POST"])
def create_order():
    send_order_notification()
    return {"message": "Order placed successfully"}

