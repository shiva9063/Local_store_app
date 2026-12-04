from .connection import get_connection


def add_to_cart(product_id, user_id):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT id, name, price
            FROM products
            WHERE id = %s
        """, (product_id,))

        product = cursor.fetchone()

        if product:
            cursor.execute("""
                INSERT INTO cart
                (user_id, product_id, product_name, quantity, price)
                VALUES (%s, %s, %s, 1, %s)
                ON DUPLICATE KEY UPDATE quantity = quantity + 1
            """, (
                user_id,
                product['id'],
                product['name'],
                product['price']
            ))

            conn.commit()

    finally:
        cursor.close()
        conn.close()