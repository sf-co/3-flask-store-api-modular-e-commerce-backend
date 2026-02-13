from flask import Blueprint, request, jsonify
from app import db
from app.models import Order, OrderItem, Cart, CartItem, User
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.schemas import orders_schema

orders_bp = Blueprint("orders", __name__)

# Checkout (cart -> order)
@orders_bp.route("/", methods=["POST"])
@jwt_required()
def create_order():
  user_id = get_jwt_identity()
  cart = Cart.query.filter_by(user_id=user_id).first_or_404()
  if not cart.items:
    return jsonify({"error": "Cart is empty"}), 400

  order = Order(user_id=user_id)
  db.session.add(order)
  db.session.commit()

  for item in cart.items:
    order_item = OrderItem(order_id=order.id,
                          product_id=item.product_id,
                          quantity=item.quantity,
                          price=item.product.price)
    db.session.add(order_item)

  # Clear cart
  CartItem.query.filter_by(cart_id=cart.id).delete()
  db.session.commit()

  return orders_schema.jsonify([order]), 201

# View all orders for user
@orders_bp.route("/", methods=["GET"])
@jwt_required()
def get_orders():
  user_id = get_jwt_identity()
  orders = Order.query.filter_by(user_id=user_id).all()

  return orders_schema.jsonify(orders)
