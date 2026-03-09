from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)

# CORS enable karna zaroori hai taaki aapka HTML/JS is local server se data le sake
CORS(app)

# 🔐 SECRET KEYS: Ye details ab frontend mein nahi, balki sirf yahan backend par rahengi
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
    """
    Frontend request aane par yeh function strictly keys return karta hai.
    """
    try:
        return jsonify(CONFIG_DATA), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Localhost port 5000 par Flask server start hoga
    print("🚀 Python Backend is running on http://127.0.0.1:5000")
    print("👉 Ab aap apna index.html browser mein open kar sakte hain.")
    app.run(debug=True, port=5000)
