from flask import Blueprint, request
from services.dynamodb import add_to_cart

cart_bp = Blueprint("cart", __name__)

@cart_bp.route("/add", methods=["POST"])
def add_item():
    data = request.json
    add_to_cart(data)
    return {"message": "Item added to cart"}

