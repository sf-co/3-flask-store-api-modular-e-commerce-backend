from app import ma
from app.models import User, Product, CartItem, Order, OrderItem

# User schema
class UserSchema(ma.SQLAlchemyAutoSchema):
  class Meta:
    model = User
    load_instance = True
    exclude = ("password_hash",)

user_schema = UserSchema()
users_schema = UserSchema(many=True)

# Product schema
class ProductSchema(ma.SQLAlchemyAutoSchema):
  class Meta:
    model = Product
    load_instance = True

product_schema = ProductSchema()
products_schema = ProductSchema(many=True)

# CartItem schema
class CartItemSchema(ma.SQLAlchemyAutoSchema):
  product = ma.Nested(ProductSchema)
  class Meta:
    model = CartItem
    include_fk = True
    load_instance = True

cart_items_schema = CartItemSchema(many=True)

# OrderItem schema
class OrderItemSchema(ma.SQLAlchemyAutoSchema):
  product = ma.Nested(ProductSchema)
  class Meta:
    model = OrderItem
    include_fk = True
    load_instance = True

order_items_schema = OrderItemSchema(many=True)

# Order schema
class OrderSchema(ma.SQLAlchemyAutoSchema):
  items = ma.Nested(OrderItemSchema, many=True)
  class Meta:
    model = Order
    load_instance = True

order_schema = OrderSchema()
orders_schema = OrderSchema(many=True)
