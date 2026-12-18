from flask import Flask, render_template, request    #render template finds the HTML file and request holds everything which is received as a request


app = Flask(__name__)

@app.route("/register", methods=["GET","POST"])    #methods receives the request type GET: the browser asking to see the page and POST: delivering the data
def register():
    if request.method == "POST":     #if the request method was POST
        name = request.form["name"]           #the [] inside values must match the form's name = " " attribute values
        email = request.form["email"]
        password = request.form["password"]
        print(name, email, password)            #prints the provided values
        return "Received"                       
    return render_template("register.html")    #finds the file and send it as a page to the browser. 



if __name__ == "__main__":
    app.run(debug=True)