import psycopg
from config import DB_CONFIG
from dotenv import load_dotenv
from psycopg.rows import dict_row


def connect_to_db(config):
    try:
        conn = psycopg.connect(
            host=config["host"],
            dbname=config["dbname"],
            user=config["user"],
            password=config["password"],
        )
        return conn
    except psycopg.OperationalError as err:
        print(f"DB connection error: {err}")
        return None


def run_query(conn, query):
    with conn.cursor(row_factory=dict_row) as cursor:
        cursor.execute(query)
        return cursor.fetchall()


if __name__ == "__main__":
    load_dotenv()
    conn = connect_to_db(DB_CONFIG)
    if conn:
        print(run_query(conn, "SELECT * FROM employees"))
