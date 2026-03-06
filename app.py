from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Flask App"

@app.route("/about")
def about():
    return "About Page"

@app.route("/user/<name>")
def user(name):
    return f"Hello {name}"

@app.route("/api/data")
def api_data():
    return jsonify({"name": "Mahesh", "role": "Developer"})

@app.route("/submit", methods=["POST"])
def submit():
    username = request.form.get("username")
    return f"Submitted by {username}"