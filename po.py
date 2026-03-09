from flask import Flask, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)

# CORS enable karna zaroori hai taaki Netlify se request accept ho sake
CORS(app)

# 🔐 SECRET KEYS
CONFIG_DATA = {
    "firebase": {
        "apiKey": "AIzaSyDtLbKAaZLHJVArRn14Jw1Ck-wPfBu2kCI",
        "authDomain": "food-automation-9b724.firebaseapp.com",
        "databaseURL": "https://food-automation-9b724-default-rtdb.firebaseio.com",
        "projectId": "food-automation-9b724",
        "storageBucket": "food-automation-9b724.firebasestorage.app",
        "messagingSenderId": "420240763485",
        "appId": "1:420240763485:web:3f740ce8cb7fa36dd57bb4",
        "measurementId": "G-D0NWE1KEG5"
    },
    "cloudinary": {
        "cloud_name": "densgcuvk",
        "upload_preset": "gabogg"
    }
}

@app.route('/get-config', methods=['GET'])
def get_config():
    try:
        return jsonify(CONFIG_DATA), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Render ke liye host='0.0.0.0' aur dynamic port fix
    port = int(os.environ.get("PORT", 10000))
    print(f"🚀 Server starting on port {port}...")
    app.run(host='0.0.0.0', port=port)