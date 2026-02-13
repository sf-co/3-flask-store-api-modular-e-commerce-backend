from flask import Blueprint, request, jsonify
from app import db
from app.models import Product
from flask_jwt_extended import jwt_required
from app.utils import admin_required
from app.schemas import product_schema, products_schema
# from flask_restx import Namespace, Resource, fields

products_bp = Blueprint("products", __name__)
# products_bp = Namespace("Products", description="Product operations")

# product_model = products_bp.model('Product', {
#   'name': fields.String(required=True),
#   'price': fields.Float(required=True)
# })

# @products_bp.route("/")
# class ProductList(Resource):
#   @products_bp.param("page", "Page number", type=int)
#   @products_bp.param("per_page", "Items per page", type=int)
#   @products_bp.param("min_price", "Minimum price", type=float)
#   @products_bp.param("max_price", "Maximum price", type=float)
#   @products_bp.param("search", "Search keyword in product name", type=str)
#   def get(self):
#     """
#     Get all products with optional pagination and filtering
#     Query Params:
#     - page (int): page number, default=1
#     - per_page (int): items per page, default=10
#     - min_price (float): minimum product price
#     - max_price (float): maximum product price
#     - search (str): search keyword in product name
#     """
#     page = request.args.get("page", 1, type=int)
#     per_page = request.args.get("per_page", 10, type=int)
#     min_price = request.args.get("min_price", type=float)
#     max_price = request.args.get("max_price", type=float)
#     search = request.args.get("search", type=str)

#     query = Product.query

#     # Apply filters
#     if min_price is not None:
#       query = query.filter(Product.price >= min_price)
#     if max_price is not None:
#       query = query.filter(Product.price <= max_price)
#     if search:
#       query = query.filter(Product.name.ilike(f"%{search}%"))

#     # Pagination
#     paginated = query.paginate(page=page, per_page=per_page, error_out=False)
#     products = paginated.items

#     return {
#       "total": paginated.total,
#       "pages": paginated.pages,
#       "current_page": paginated.page,
#       "per_page": paginated.per_page,
#       "products": products_schema.dump(products)
#     }

#   @jwt_required()
#   @admin_required
#   @products_bp.expect(product_model)
#   def post(self):
#     data = request.get_json()
#     product = Product(name=data["name"], price=data["price"])
#     db.session.add(product)
#     db.session.commit()
#     return product_schema.dump(product), 201
    
# Create Product
@products_bp.route("/", methods=["POST"])
@jwt_required()
@admin_required
def create_product():
  data = request.get_json()
  product = Product(name=data["name"], price=data["price"])
  db.session.add(product)
  db.session.commit()
  return product_schema.jsonify(product), 201

# Get All Products
@products_bp.route("/", methods=["GET"])
@jwt_required()
def get_products():
  products = Product.query.all()
  return products_schema.jsonify(products)

# Get Single Product
@products_bp.route("/<int:id>", methods=["GET"])
@jwt_required()
@admin_required
def get_product(id):
  product = Product.query.get_or_404(id)
  return product_schema.jsonify(product)

# Update Product
@products_bp.route("/<int:id>", methods=["PUT"])
@jwt_required()
@admin_required
def update_product(id):
  product = Product.query.get_or_404(id)
  data = request.get_json()
  product.name = data.get("name", product.name)
  product.price = data.get("price", product.price)
  db.session.commit()
  return product_schema.jsonify(product)

# Delete Product
@products_bp.route("/<int:id>", methods=["DELETE"])
@jwt_required()
@admin_required
def delete_product(id):
  product = Product.query.get_or_404(id)
  db.session.delete(product)
  db.session.commit()
  return jsonify({"message": "Product deleted"})
