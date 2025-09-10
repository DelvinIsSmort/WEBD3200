import psycopg2

conn = psycopg2.connect(
    dbname="course_project",
    user="postgres",
    password="PGAdmin4",
    host="localhost",
    port="5432"
)

cur = conn.cursor()
cur.execute("SELECT NOW();")
print("Current time:", cur.fetchone())

conn.close()