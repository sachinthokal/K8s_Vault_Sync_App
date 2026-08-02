import os
import time
from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Mounted file path by CSI Driver 
SECRET_FILE_PATH = "/mnt/secrets/db-password"

def read_secret():
    """ Reads the secret from the mounted file and returns its status."""
    if os.path.exists(SECRET_FILE_PATH):
        try:
            with open(SECRET_FILE_PATH, "r") as file:
                secret_value = file.read().strip()
                # Mask the secret value for display purposes and show only the first and last character
                if len(secret_value) > 2:
                    masked_secret = secret_value[0] + "*" * (len(secret_value) - 2) + secret_value[-1]
                else:
                    masked_secret = "***"
                
                return {
                    "status": "SUCCESS",
                    "raw_length": len(secret_value),
                    "masked_value": masked_secret,
                    "path": SECRET_FILE_PATH,
                    "last_checked": time.strftime("%Y-%m-%d %H:%M:%S")
                }
        except Exception as e:
            return {"status": "ERROR", "message": str(e)}
    else:
        return {
            "status": "NOT_FOUND",
            "message": f"Secret file not found at {SECRET_FILE_PATH}. Is CSI driver mounted?",
            "last_checked": time.strftime("%Y-%m-%d %H:%M:%S")
        }

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/secret-status")
def secret_status():
    data = read_secret()
    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)