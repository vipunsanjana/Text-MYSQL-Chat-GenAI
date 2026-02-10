import mysql.connector
from mysql.connector import Error
from app.utils.config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME
from app.utils.logger import get_logger

logger = get_logger()

def get_connection():
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        logger.info("Database connection established successfully")
        return conn
    except Error as e:
        logger.error(f"Database connection failed: {e}")
        return None
