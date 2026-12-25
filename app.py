
from flask import Flask, request, render_template, redirect, url_for, session,Blueprint ,flash
from cart_routes import cart_bp
import os


from database.create_table import create_user_table
from database.insert_data import register_user
from database.verification import verify_user, check_user_for_otp
from database.products import get_products,get_product_by_id
from database.extract_data import get_products_by_category
from database.wishlist import add_to_wishlist,get_wishlist,remove_from_wishlist

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")
# app.secret_key = os.environ.get(
#     "SECRET_KEY",
#     "local-store-development-secret-key-123"
# )
app.register_blueprint(cart_bp)
# ---------------- HOME PAGE ----------------

@app.route("/")
def home():

    user = session.get("user")

    # Fetch fresh products from SQL
    fresh_products = get_products()

    return render_template(
        "index.html",
        user=user,
        products=fresh_products
    )


# ---------------- SIGNUP ----------------

@app.route('/signup', methods=['GET', 'POST'])
def signup():

    if request.method == 'POST':

        Name = request.form.get('name')
        Surname = request.form.get('Surname')
        Contact = request.form.get('contact')
        Email = request.form.get('email')
        Password = request.form.get('password')
        Confirm_password = request.form.get('confirm_password')

        if Password != Confirm_password:
            return render_template(
                'signup.html',
                message="Password does not match!"
            )

        create_user_table()

        message = register_user(
            Name, Surname, Email, Contact, Password
        )

        return render_template('signup.html', message=message)

    return render_template("signup.html")


# ---------------- LOGIN ----------------

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        login_type = request.form.get('login_type')
        identity = request.form.get('identity')
        password = request.form.get('password')
        otp = request.form.get('otp')

        if password:

            user = verify_user(login_type, identity, password)

            if user:
                session["user"] = {
                    "id": user[0],
                    "name": user[1],
                    "surname": user[2],
                    "email": user[3],
                    "contact": user[4]
                }

                return redirect(url_for('home'))

        elif otp:

            if login_type == 'email':

                generated_otp = check_user_for_otp(
                    login_type, identity
                )

                if generated_otp:
                    session['login_otp'] = generated_otp
                    session['otp_identity'] = identity

                    return "OTP generated: " + generated_otp

                return "Email not registered!"

    return render_template("signin.html")


# ---------------- ACCOUNT ----------------

@app.route("/account")
def account():

    if "user" not in session:
        return redirect(url_for("login"))

    return render_template(
        "account.html",
        user=session["user"]
    )


# ---------------- LOGOUT ----------------

@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect(url_for("home"))


# ---------------- PRODUCT CATEGORIES ----------------

@app.route("/fruits")
def fruits():
    category = request.args.get('category')
    products=get_products_by_category(category)
    return render_template(
        "fruits.html",
        products=products,
        user=session.get("user")
    )


@app.route("/vegetables")
def vegetables():
    category = request.args.get('category')
    print(category)
    products=get_products_by_category(category)
    
    return render_template(
        "vegetables.html",
        products=products,
        user=session.get("user")
    )


@app.route("/groceries")
def groceries():
    category = request.args.get('category')
    products=get_products_by_category(category)
    return render_template(
        "groceries.html",
        products=products,
        user=session.get("user")
    )


@app.route("/dairy-products")
def dairy_products():
    category = request.args.get('category')
    products=get_products_by_category(category)
    return render_template(
        "dairy_products.html",
        products=products,
        user=session.get("user")
    )

@app.route("/dry-fruits")
def dry_fruits():
    category = request.args.get('category')
    products=get_products_by_category(category)
    return render_template(
        "dry_fruits.html",
        products=products,
        user=session.get("user")
    )

@app.route("/special-offers")
def special_offers():

    return render_template(
        "special_offers.html",
        user=session.get("user")
    )


@app.route('/buy-now/<int:product_id>', methods=['GET', 'POST'])
def buy_now(product_id):
    # Check login status
    if 'user' not in session:
        flash("Please login first to buy products.", "error")
        return redirect(url_for('login'))
    product = get_product_by_id(product_id)  # Use your DB function

    if not product:
        return "Product not found", 404

    if request.method == 'POST':

        quantity = float(request.form.get('quantity', 1))

        if quantity <= 0 or quantity > product['quantity']:
            flash("Invalid product quantity")
            return redirect(url_for('buy_now', product_id=product_id))

        # Next: proceed to checkout

    return render_template(
        'buy_now.html',
        product=product
    )


# ---------------- ADD TO CART ----------------



@app.route('/add-to-wishlist/<int:product_id>', methods=['POST'])
def add_to_wishlist_route(product_id):

    if 'user' not in session:
        flash("Please login to add products to wishlist")
        return redirect(url_for('login'))

    user_id = session['user']['id']

    add_to_wishlist(product_id, user_id)

    flash("Product added to wishlist successfully!")

    return redirect(url_for('home'))

@app.route('/remove-wishlist/<int:product_id>', methods=['POST'])
def remove_wishlist(product_id):

    if 'user' not in session:
        flash("Please login first")
        return redirect(url_for('login'))

    user_id = session['user']['id']

    remove_from_wishlist(product_id, user_id)

    flash("Product removed from wishlist successfully!")

    return redirect(url_for('my_wishlist'))

@app.route('/my-wishlist')
def my_wishlist():

    if 'user' not in session:
        flash("Please login to view your wishlist")
        return redirect(url_for('login'))

    user_id = session['user']['id']

    # We will fetch wishlist products here
    products=get_wishlist(user_id)

    return render_template('wishlist.html',products=products)
# ---------------- RUN APPLICATION ----------------

if __name__ == '__main__':
    app.run(debug=True)
