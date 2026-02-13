from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_marshmallow import Marshmallow
from flask_restx import Api
import secrets

db = SQLAlchemy()
jwt = JWTManager()
ma = Marshmallow() 

def create_app():
  app = Flask(__name__, instance_relative_config=True)
  app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
  app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
  app.config["JWT_SECRET_KEY"] = secrets.token_hex(32) # change in production!

  db.init_app(app)
  jwt.init_app(app)
  ma.init_app(app)

  # Initialize Flask-RESTX API
  api = Api(app,
            version="1.0",
            title="Flask Store API",
            description="A modular Flask e-commerce API with JWT & Marshmallow",
            doc="/docs")  # Swagger UI at /docs

  # Blueprints
  from app.users.routes import users_bp
  from app.products.routes import products_bp
  from app.cart.routes import cart_bp
  from app.orders.routes import orders_bp

  api.add_namespace(users_bp, path="/users")
  # app.register_blueprint(users_bp, url_prefix="/users")
  # api.add_namespace(users_bp, path="/products")  
  app.register_blueprint(products_bp, url_prefix="/products")
  app.register_blueprint(cart_bp, url_prefix="/cart")
  app.register_blueprint(orders_bp, url_prefix="/orders")

  # Attach API to app
  app.api = api
  
  # Create DB tables
  with app.app_context():
    db.create_all()

  return app
