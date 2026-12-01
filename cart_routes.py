from flask import Blueprint, session, redirect, url_for, render_template,flash
from database.cart import add_to_cart
from database.connection import get_connection

cart_bp = Blueprint('cart', __name__)


@cart_bp.route('/add-to-cart/<int:product_id>', methods=['POST'])
def add_to_cart_route(product_id):

    if 'user' not in session:
        return redirect(url_for('login'))

    user_id = session['user']['id']

    add_to_cart(product_id, user_id)

    return redirect(url_for('home'))



@cart_bp.route('/my-cart')
def my_cart():

    if 'user' not in session:
        return redirect(url_for('login'))

    user_id = session['user']['id']

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                c.product_id,
                c.product_name,
                c.quantity,
                c.price,
                p.image,
                p.category
            FROM cart AS c
            LEFT JOIN products AS p
                ON c.product_id = p.id
            WHERE c.user_id = %s
        """, (user_id,))

        cart_items = cursor.fetchall()

        total_items = sum(item['quantity'] for item in cart_items)

        total_price = sum(
            item['price'] * item['quantity']
            for item in cart_items
        )

        delivery_charge = 0 if total_price >= 500 else 40

        grand_total = total_price + delivery_charge

    finally:
        cursor.close()
        conn.close()

    return render_template(
        'add_to_cart.html',
        cart_items=cart_items,
        total_items=total_items,
        total_price=total_price,
        delivery_charge=delivery_charge,
        grand_total=grand_total
    )

# REMOVE PARTICULAR PRODUCT
@cart_bp.route("/remove/<int:product_id>", methods=["POST"])
def remove_from_cart(product_id):

    user = session.get("user")

    if not user:
        return redirect(url_for("login"))
    user_id=user['id']
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        DELETE FROM cart
        WHERE user_id = %s AND product_id = %s
    """

    cursor.execute(query, (user_id, product_id))

    conn.commit()

    cursor.close()
    conn.close()

    flash("Product removed from cart successfully!", "success")

    return redirect(url_for("cart.my_cart"),code=303)


# REMOVE ALL PRODUCTS
@cart_bp.route("/clear", methods=["POST"])
def clear_cart():

    user= session.get("user")

    if not user:
        return redirect(url_for("login"))
    
    user_id=user['id']

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        DELETE FROM cart
        WHERE user_id = %s
    """

    cursor.execute(query, (user_id,))

    conn.commit()

    cursor.close()
    conn.close()

    flash("All products removed from cart!", "success")

    return redirect(url_for("cart.my_cart"))