from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Product, Cart, Order

app = Flask(__name__)

# ---------------- CONFIG ----------------
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///store.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "secretkey123"

db.init_app(app)

with app.app_context():
    db.create_all()


# ---------------- HOME ----------------
@app.route("/")
def home():
    products = Product.query.all()
    return render_template("index.html", products=products)


# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if not username or not password:
            return "Username and Password are required"

        if User.query.filter_by(username=username).first():
            return "User already exists"

        user = User(
            username=username,
            password=generate_password_hash(password)
        )

        db.session.add(user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):

            session["user"] = user.username

            return redirect(url_for("products"))

        return "Invalid username or password"

    return render_template("login.html")


# ---------------- PRODUCTS ----------------
@app.route("/products")
def products():

    all_products = Product.query.all()

    return render_template(
        "products.html",
        products=all_products
    )


# ---------------- ADD PRODUCT ----------------
@app.route("/add-product", methods=["GET", "POST"])
def add_product():

    if request.method == "POST":

        name = request.form.get("name")
        price = request.form.get("price")
        image = request.form.get("image")

        if not name or not price or not image:
            return "All fields are required"

        product = Product(
            name=name,
            price=float(price),
            image=image
        )

        db.session.add(product)
        db.session.commit()

        return redirect(url_for("products"))

    return render_template("add_product.html")


# ---------------- ADD TO CART ----------------
@app.route("/add-to-cart/<int:product_id>")
def add_to_cart(product_id):

    if "user" not in session:
        return redirect(url_for("login"))

    username = session["user"]

    item = Cart.query.filter_by(
        user_name=username,
        product_id=product_id
    ).first()

    if item:
        item.quantity += 1
    else:
        item = Cart(
            user_name=username,
            product_id=product_id,
            quantity=1
        )
        db.session.add(item)

    db.session.commit()

    return redirect(url_for("cart"))


# ---------------- CART ----------------
@app.route("/cart")
def cart():

    if "user" not in session:
        return redirect(url_for("login"))

    username = session["user"]

    cart_items = Cart.query.filter_by(
        user_name=username
    ).all()

    products = []
    total = 0

    for item in cart_items:

        product = Product.query.get(item.product_id)

        if product:

            item_total = product.price * item.quantity
            total += item_total

            products.append({
                "id": product.id,
                "name": product.name,
                "price": product.price,
                "image": product.image,
                "quantity": item.quantity,
                "item_total": item_total
            })

    return render_template(
        "cart.html",
        products=products,
        total=total
    )


# ---------------- CHECKOUT ----------------
@app.route("/checkout", methods=["GET", "POST"])
def checkout():

    if "user" not in session:
        return redirect(url_for("login"))

    username = session["user"]

    cart_items = Cart.query.filter_by(
        user_name=username
    ).all()

    if len(cart_items) == 0:
        return redirect(url_for("cart"))

    if request.method == "POST":

        address = request.form.get("address")

        if not address:
            return "Address is required"

        for item in cart_items:

            product = Product.query.get(item.product_id)

            if product:

                order = Order(
                    user_name=username,
                    product_name=product.name,
                    total_price=product.price * item.quantity,
                    address=address,
                    status="COD Pending"
                )

                db.session.add(order)

        Cart.query.filter_by(
            user_name=username
        ).delete()

        db.session.commit()

        return redirect(url_for("orders"))

    return render_template("checkout.html")


# ---------------- ORDERS ----------------
@app.route("/orders")
def orders():

    if "user" not in session:
        return redirect(url_for("login"))

    username = session["user"]

    all_orders = Order.query.filter_by(
        user_name=username
    ).all()

    return render_template(
        "orders.html",
        orders=all_orders
    )


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect(url_for("login"))


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)