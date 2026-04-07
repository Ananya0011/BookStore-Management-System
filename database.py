import mysql.connector
from mysql.connector import Error

def get_db():
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="bookstore"
        )
        return db
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def close_db(db=None):
    if db:
        db.close()