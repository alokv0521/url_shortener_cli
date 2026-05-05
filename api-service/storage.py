import psycopg2

from dotenv import load_dotenv
import os
load_dotenv()



def connection():
    return psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )

def save_url(short_id, original_url):
    conn = connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO urls (short_id, original_id) VALUES (%s, %s)",
        (short_id, original_url)
    )

    conn.commit()
    cur.close()
    conn.close()

def get_original_url(short_id):
    conn = connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT original_id FROM urls WHERE short_id = %s",
        (short_id,)
    )

    result = cur.fetchone()

    cur.close()
    conn.close()

    return result[0] if result else None


# print(get_original_url("123456"))