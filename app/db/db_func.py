from app.db.connection import get_connection
from mysql.connector import Error
from app.utils.logger import get_logger

logger = get_logger(__name__)


def get_schema():
    """
    Fetch and return the database schema as a list of tuples:
    (table_name, column_name, data_type)
    """
    conn = get_connection()
    if conn is None:
        logger.error("Database connection failed.")
        return []

    cursor = None
    schema_info = []
    try:
        cursor = conn.cursor()
        query = """
        SELECT TABLE_NAME, COLUMN_NAME, DATA_TYPE
        FROM INFORMATION_SCHEMA.COLUMNS
        WHERE TABLE_SCHEMA = DATABASE()
        ORDER BY TABLE_NAME, ORDINAL_POSITION
        """
        cursor.execute(query)
        schema_info = cursor.fetchall()

        logger.info("Database schema fetched successfully.")
        for table, column, dtype in schema_info:
            logger.debug(f"{table}.{column} -> {dtype}")

    except Error as e:
        logger.error(f"Error fetching schema: {e}")

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return schema_info


def run_query(query: str, fetch: bool = True):
    """
    Run a SQL query and optionally fetch results.

    Args:
        query (str): The SQL query to run.
        fetch (bool): Whether to fetch and return results (default True).

    Returns:
        list: Query results if fetch=True, otherwise None.
    """
    conn = get_connection()
    if conn is None:
        logger.error("Database connection failed.")
        return []

    cursor = None
    results = []
    try:
        cursor = conn.cursor()
        logger.info(f"Running SQL query:\n{query}")
        cursor.execute(query)

        if fetch:
            results = cursor.fetchall()
            logger.info(f"Query returned {len(results)} rows.")
            for row in results:
                logger.debug(row)

    except Error as e:
        logger.error(f"SQL query failed: {e}")

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return results
