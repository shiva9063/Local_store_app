from .connection import get_connection



def get_products():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        query = "SELECT id, name, category, image,price,unit FROM products"
        cursor.execute(query)

        columns = [col[0] for col in cursor.description]

        products = [
            dict(zip(columns, row))
            for row in cursor.fetchall()
        ]

        return products

    finally:
        cursor.close()
        conn.close()

def get_product_by_id(product_id):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = "SELECT * FROM products WHERE id = %s"
        cursor.execute(query, (product_id,))

        product = cursor.fetchone()

        return product

    except Exception as e:
        print("Error:", e)
        return None

    finally:
        cursor.close()
        connection.close()