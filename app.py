from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    app_env = os.getenv("APP_ENV", "not-set")
    db_password = os.getenv("DB_PASSWORD", "not-set")
    return (
        f"<h1>Flask K8s Config Demo</h1>"
        f"<p>APP_ENV: {app_env}</p>"
        f"<p>DB_PASSWORD: {db_password}</p>"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
