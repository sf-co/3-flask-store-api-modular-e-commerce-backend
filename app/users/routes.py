from flask import Blueprint, request, jsonify
from app import db
from app.models import User, Cart
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app.schemas import user_schema, users_schema
from flask_restx import Namespace, Resource, fields

users_bp = Namespace("Users", description="User operations")

# Marshmallow + Flask-RESTX models for Swagger docs
user_model = users_bp.model('User', {
  'username': fields.String(required=True, description="Username"),
  'email': fields.String(required=True, description="Email"),
  'password': fields.String(required=True, description="Password"),
  'role': fields.String(description="User role: user/admin")
})

login_model = users_bp.model('Login', {
  'username': fields.String(required=True),
  'password': fields.String(required=True)
})

@users_bp.route("/register")
class UserRegister(Resource):
  @users_bp.expect(user_model)
  @users_bp.response(201, 'User registered')
  def post(self):
    data = request.get_json()
    if User.query.filter_by(username=data["username"]).first():
      return {"error": "Username exists"}, 400

    user = User(username=data["username"], email=data["email"], role=data.get("role","user"))
    user.set_password(data["password"])
    db.session.add(user)
    db.session.commit()

    # Auto-create cart
    cart = Cart(user_id=user.id)
    db.session.add(cart)
    db.session.commit()
    return user_schema.dump(user), 201

@users_bp.route("/login")
class UserLogin(Resource):
  @users_bp.expect(login_model)
  @users_bp.response(200, "Login successful")
  @users_bp.response(401, "Invalid credentials")
  def post(self):
    data = request.get_json()
    user = User.query.filter_by(username=data["username"]).first()
    if not user or not user.check_password(data["password"]):
      return {"error": "Invalid credentials"}, 401

    token = create_access_token(identity=user.id)
    return {"access_token": token}, 200

@users_bp.route("/me")
class UserMe(Resource):
  @jwt_required()
  def get(self):
    user_id = get_jwt_identity()
    user = User.query.get_or_404(user_id)
    return user_schema.dump(user)

# users_bp = Blueprint("users", __name__)

# # Register user
# @users_bp.route("/register", methods=["POST"])
# def register():
#   data = request.get_json()
#   if User.query.filter_by(username=data["username"]).first():
#     return jsonify({"error": "Username already exists"}), 400

#   user = User(username=data["username"], email=data["email"])
#   user.role = data.get("role", "user")  # "admin" or "user"
#   user.set_password(data["password"])
#   db.session.add(user)
#   db.session.commit()

#   # auto-create cart
#   cart = Cart(user_id=user.id)
#   db.session.add(cart)
#   db.session.commit()

#   return user_schema.jsonify(user), 201

# # Login user
# @users_bp.route("/login", methods=["POST"])
# def login():
#   data = request.get_json()
#   user = User.query.filter_by(username=data["username"]).first()
#   if not user or not user.check_password(data["password"]):
#     return jsonify({"error": "Invalid credentials"}), 401

#   access_token = create_access_token(identity=user.id)
#   return jsonify({"access_token": access_token}), 200

# # Get current user
# @users_bp.route("/me", methods=["GET"])
# @jwt_required()
# def get_me():
#   user_id = get_jwt_identity()
#   user = User.query.get_or_404(user_id)
#   return user_schema.jsonify(user)

# # Create User
# @users_bp.route("/", methods=["POST"])
# def create_user():
#   data = request.get_json()
#   user = User(username=data["username"], email=data["email"])
#   db.session.add(user)
#   db.session.commit()

#   # Auto-create cart
#   cart = Cart(user_id=user.id)
#   db.session.add(cart)
#   db.session.commit()

#   return user_schema.jsonify(user), 201

# # Get All Users
# @users_bp.route("/", methods=["GET"])
# @jwt_required()
# def get_users():
#   users = User.query.all()
#   return users_schema.jsonify(users)

# # Update User
# @users_bp.route("/<int:id>", methods=["PUT"])
# @jwt_required()
# def update_user(id):
#   user = User.query.get_or_404(id)
#   data = request.get_json()
#   user.username = data.get("username", user.username)
#   user.email = data.get("email", user.email)
#   db.session.commit()
#   return jsonify({"message": "User updated"})

# # Delete User
# @users_bp.route("/<int:id>", methods=["DELETE"])
# @jwt_required()
# def delete_user(id):
#   user = User.query.get_or_404(id)
#   db.session.delete(user)
#   db.session.commit()
#   return jsonify({"message": "User deleted"})
