import os
import mysql.connector as mysql
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_connection():
    return mysql.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
        database=os.getenv("DB_NAME"),
    )

# Test the connection
if __name__ == "__main__":
    try:
        conn = get_connection()
        print("✅ Database connection successful!")
        conn.close()
    except mysql.Error as e:
        print(f"❌ Database connection failed: {e}")
