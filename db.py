import psycopg

conn_string = "host=localhost port=5432 dbname=test_db user=postgres password=postgres"

def get_connection():
  return psycopg.connect(conn_string)