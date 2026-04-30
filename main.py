from flask import Flask
# from endpoints import api_bp


app = Flask(__name__)

# app.register_blueprint(api_bp)


@app.get("/")
def api_landing():
    return "<p>Welcome to Docuchain API Landing</p>"
