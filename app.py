from flask import Flask, render_template, request
from  werkzeug.security import generate_password_hash
from db import get_connection
import mysql.connector

app = Flask(__name__)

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
            return "Registered successfully"
        except mysql.connector.errors.IntegrityError:
            return "This email is already registered"
             
        finally:
            if cursor is not None:
                cursor.close()
            if connection is not None:
                connection.close()
            
                        
    return render_template("register.html")    



if __name__ == "__main__":
    app.run(debug=True)