import os
import mysql.connector
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash

load_dotenv()

connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = connection.cursor()

name = "Test User"
email = "test@example.com"
password = generate_password_hash("test123")

query = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"
cursor.execute(query,(name, email, password))
connection.commit()

cursor.execute("SELECT id, name, email, role FROM users")
for row in cursor.fetchall():
    print(row)

cursor.close()
connection.close()