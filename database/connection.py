import mysql.connector

def get_connection():
    conn=mysql.connector.connect(
        host='localhost',
        user='root',
        password='shiva1234',
        database='local_store_db'
    ) 
    return conn 


# import os
# import mysql.connector


# def get_connection():

#     required_vars = [
#         "DB_HOST",
#         "DB_USER",
#         "DB_PASSWORD",
#         "DB_NAME"
#     ]

#     missing = [
#         key for key in required_vars
#         if not os.environ.get(key)
#     ]

#     if missing:
#         raise ValueError(
#             f"Missing environment variables: {', '.join(missing)}"
#         )

#     return mysql.connector.connect(
#         host=os.environ["DB_HOST"],
#         user=os.environ["DB_USER"],
#         password=os.environ["DB_PASSWORD"],
#         database=os.environ["DB_NAME"],
#         port=int(os.environ.get("DB_PORT", 4000)),
#         ssl_verify_cert=True
#     )
