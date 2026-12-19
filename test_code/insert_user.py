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
password = generate_password_hash("test123")       #generates a hashed password(scrambled text) and the real password never gets stored in the database.

query = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"   #%s takes every value as a data not as a SQL command.
cursor.execute(query,(name, email, password))
connection.commit()

cursor.execute("SELECT id, name, email, role FROM users")
for row in cursor.fetchall():                                 #fetchall() fetches every data as a tuple.
    print(row)

cursor.close()
connection.close()