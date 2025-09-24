import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="portfolio_user",
        password="strongpassword",
        database="portfolio"
    )
