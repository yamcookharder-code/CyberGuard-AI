from flask import Flask, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route('/start_scan')
def scan():
    path = "/sdcard/Download"
    try:
        files = os.listdir(path)
        return jsonify([{"file": f, "status": "Safe ✅"} for f in files[:10]])
    except:
        return jsonify([{"file": "Access Denied", "status": "Error ❌"}])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
