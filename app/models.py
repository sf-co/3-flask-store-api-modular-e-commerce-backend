from . import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  username = db.Column(db.String(80), unique=True, nullable=False)
  email = db.Column(db.String(120), unique=True, nullable=False)
  password_hash = db.Column(db.String(128), nullable=False)
  role = db.Column(db.String(20), default="user")  # "user" or "admin"

  cart = db.relationship("Cart", backref="user", uselist=False)
  orders = db.relationship("Order", backref="user", lazy=True)

  def set_password(self, password):
    self.password_hash = generate_password_hash(password)

  def check_password(self, password):
    return check_password_hash(self.password_hash, password)
  
  def is_admin(self):
    return self.role == "admin"

class Product(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  name = db.Column(db.String(120), nullable=False)
  price = db.Column(db.Float, nullable=False)

class Cart(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
  items = db.relationship("CartItem", backref="cart", cascade="all, delete")

class CartItem(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  cart_id = db.Column(db.Integer, db.ForeignKey("cart.id"), nullable=False)
  product_id = db.Column(db.Integer, db.ForeignKey("product.id"), nullable=False)
  quantity = db.Column(db.Integer, default=1)
  product = db.relationship("Product")

class Order(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
  created_at = db.Column(db.DateTime, default=datetime.utcnow)
  items = db.relationship("OrderItem", backref="order", cascade="all, delete")

class OrderItem(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  order_id = db.Column(db.Integer, db.ForeignKey("order.id"), nullable=False)
  product_id = db.Column(db.Integer, db.ForeignKey("product.id"), nullable=False)
  quantity = db.Column(db.Integer, default=1)
  price = db.Column(db.Float, nullable=False)
  product = db.relationship("Product")
