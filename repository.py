from db import get_connection

def get_books():
  with get_connection() as conn:
    with conn.cursor() as cur:
      cur.execute("SELECT * FROM books ORDER BY id")
      return cur.fetchall()