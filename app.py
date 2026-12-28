import os
from flask import Flask, render_template, request, session, redirect, url_for
from  werkzeug.security import generate_password_hash, check_password_hash
from db import get_connection
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

@app.route("/")
def home_page():
    return render_template("home.html")

@app.route("/register", methods=["GET","POST"])    
def register():
    if request.method == "POST":     
        name = request.form["name"]           
        email = request.form["email"]
        password = request.form["password"]
        hashed = generate_password_hash(password)
        print(name, email)
        connection = None
        cursor = None
        try:
            connection = get_connection()     
            cursor = connection.cursor()
            query = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"
            cursor.execute(query, (name, email, hashed))
            connection.commit()
            return redirect(url_for("login"))
        except mysql.connector.errors.IntegrityError:
            return "This email is already registered"
             
        finally:
            if cursor is not None:
                cursor.close()
            if connection is not None:
                connection.close()

            
                        
    return render_template("register.html") 

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        connection = None
        cursor = None
        try:
            connection = get_connection()
            cursor = connection.cursor()
            cursor.execute("SELECT id, name, password, role FROM users WHERE email = %s", (email,)) 
            user = cursor.fetchone()
        finally:
            if cursor is not None:
                cursor.close()
            if connection is not None:
                connection.close()

        if user is not None and check_password_hash(user[2], password):
            session["user_id"] = user[0]
            session["name"] = user[1]
            session["role"] = user[3]
            return redirect(url_for("home_page"))
        return "wrong email or password"

    return render_template("login.html")

@app.route("/whoami")
def whoami():
    return f"logged in as {session.get('name')}"

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)