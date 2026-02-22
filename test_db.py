import psycopg

conn = psycopg.connect(
    dbname="hugatale_rag",
    user="postgres",
    password="postgres",
    host="localhost",
    port=5432,
)

cur = conn.cursor()
cur.execute("SELECT 1;")
print(cur.fetchone())

cur.close()
conn.close()
