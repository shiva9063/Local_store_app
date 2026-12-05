from database.connection import get_connection


def add_to_wishlist(product_id, user_id):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT IGNORE INTO wishlist (user_id, product_id)
        VALUES (%s, %s)
    """

    cursor.execute(query, (user_id, product_id))

    conn.commit()
    cursor.close()
    conn.close()


def get_wishlist(user_id):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT products.*
        FROM wishlist
        JOIN products
        ON wishlist.product_id = products.id
        WHERE wishlist.user_id = %s
    """

    cursor.execute(query, (user_id,))
    products = cursor.fetchall()

    cursor.close()
    conn.close()

    return products

def remove_from_wishlist(product_id, user_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        query = """
            DELETE FROM wishlist
            WHERE product_id = %s AND user_id = %s
        """

        cursor.execute(query, (product_id, user_id))
        conn.commit()

    finally:
        cursor.close()
        conn.close()