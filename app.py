import logging
from flask import Flask

app = Flask(__name__)
# Konfigurasi logging basic
logging.basicConfig(level=logging.INFO)

@app.route("/")
def home():
    app.logger.info("User accessed home page")
    return "Hello DevSecOps"

@app.route("/login")
def login():
    app.logger.warning("Failed login attempt")
    return "Login failed"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
