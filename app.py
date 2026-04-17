from flask import Flask, render_template, request

app  = Flask(__name__)

@app.route("/")
def home():
    return render_template("hom.html")

@app.route("/login", methods=["GET", "POST"])
def log():
    if request.method == "GET":
        return render_template("login.html")
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username == "alice" and password == "12345" :
            return render_template("deshboard.html", username = username)
        else:
            
            return render_template("login.html", error="Username or Password is wrong" )
        



if __name__ == "__main__":
    app.run(debug= True)