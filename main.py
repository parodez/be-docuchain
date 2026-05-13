from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def api_landing():
    return "<p>Welcome to Docuchain API Landing</p>"

@app.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return "GET Request is not accepted"

    return "<p>Logging in User</p>"
