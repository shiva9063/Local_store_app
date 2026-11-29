from .connection import get_connection
def get_products_by_category(category):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT *
        FROM products
        WHERE category = %s
    """

    cursor.execute(query, (category,))

    products = cursor.fetchall()

    cursor.close()
    conn.close()

    return products