from flask import Blueprint, request, jsonify
from app import db
from app.models import Cart, CartItem, Product, User
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.schemas import cart_items_schema

cart_bp = Blueprint("cart", __name__)

# Create Cart for user (if not exists)
@cart_bp.route("/", methods=["POST"])
@jwt_required()
def create_cart():
  user_id = get_jwt_identity()
  user = User.query.get_or_404(user_id)
  if user.cart:
    return jsonify({"message": "User already has a cart", "cart_id": user.cart.id}), 200
  cart = Cart(user_id=user.id)
  db.session.add(cart)
  db.session.commit()
  return jsonify({"message": "Cart created", "cart_id": cart.id}), 201

# Add item to cart
@cart_bp.route("/add", methods=["POST"])
@jwt_required()
def add_to_cart():
  user_id = get_jwt_identity()  
  data = request.get_json()
  cart = Cart.query.filter_by(user_id=user_id).first_or_404()

  item = CartItem.query.filter_by(cart_id=cart.id, product_id=data["product_id"]).first()
  if item:
    item.quantity += data.get("quantity", 1)
  else:
    item = CartItem(cart_id=cart.id, product_id=data["product_id"], quantity=data.get("quantity", 1))
    db.session.add(item)

  db.session.commit()
  return cart_items_schema.jsonify(cart.items)

# View cart
@cart_bp.route("/", methods=["GET"])
@jwt_required()
def view_cart():
  user_id = get_jwt_identity() 
  cart = Cart.query.filter_by(user_id=user_id).first_or_404()
  return cart_items_schema.jsonify(cart.items)

# Remove item from cart
@cart_bp.route("/item/<int:item_id>", methods=["DELETE"])
@jwt_required()
def remove_cart_item(item_id):
  item = CartItem.query.get_or_404(item_id)
  db.session.delete(item)
  db.session.commit()
  return jsonify({"message": "Item removed from cart"})
