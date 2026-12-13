from flask import Flask, render_template, request, redirect, url_for
import json

app = Flask(__name__)

def load_users():
    with open('users.json', 'r') as file:
        return json.load(file)

@app.route("/")
def login_page():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    users = load_users()
    username = request.form["username"]
    password = request.form["password"]

    user = users.get(username)

    if user and user["password"] == password:
        return render_template("dashboard.html", user_type=user["type"], username=username)
    else:
        return "Invalid credentials", 401

if __name__ == "__main__":
    app.run(debug=True)
