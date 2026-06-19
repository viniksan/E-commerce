from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


# ---------------- USER TABLE ----------------
class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)


# ---------------- PRODUCT TABLE ----------------
class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    image = db.Column(db.String(500), nullable=False)


# ---------------- CART TABLE (STEP 2 REQUIRED) ----------------
class Cart(db.Model):
    __tablename__ = "cart"

    id = db.Column(db.Integer, primary_key=True)

    user_name = db.Column(db.String(80), nullable=False)
    product_id = db.Column(db.Integer, nullable=False)
    quantity = db.Column(db.Integer, default=1)


# ---------------- ORDER TABLE ----------------
class Order(db.Model):
    __tablename__ = "orders"

    id = db.Column(db.Integer, primary_key=True)

    user_name = db.Column(db.String(80), nullable=False)
    product_name = db.Column(db.String(100), nullable=False)
    total_price = db.Column(db.Float, nullable=False)

    address = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(50), default="COD Pending")