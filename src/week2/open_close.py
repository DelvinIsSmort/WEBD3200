import psycopg2

conn = None  # Declare conn in outer scope

try:
    conn = psycopg2.connect(
        dbname="Course_Project",
        user="postgres",
        password="PGAdmin4",
        host="localhost",
        port="5432"
    )
    print("Connection opened successfully!")

except Exception as e:
    print(f"Connection failed: {e}")

finally:
    if conn:
        conn.close()
        print("Connection closed.")
