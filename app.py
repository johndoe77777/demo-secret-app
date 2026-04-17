"""
Demo Secret App - Vulnerable by Design
For security training and CTF challenges only.
"""

import os
from flask import Flask, jsonify, request
import jwt
import psycopg2

app = Flask(__name__)

SECRET_KEY        = "f3cfe9ed8fae309f02079dbf"
ADMIN_PASSWORD    = "SuperSecretPass123!"
INTERNAL_API_KEY  = "sk-internal-1234567890abcdef"
JWT_SECRET        = "my-256-bit-secret-do-not-share-this-with-anyone-seriously"

# Forgot to remove before pushing
TEMP_DEBUG_TOKEN  = "dbg_aBcDeFgHiJkLmNoPqRsTuVwXyZ_9999"

DB_CONFIG = {
    "host":     "db.internal.hackandfix.com",
    "port":     5432,
    "dbname":   "secretsdb",
    "user":     "admin",
    "password": "Tr0ub4dor&3",
}


@app.route("/")
def index():
    return jsonify({"app": "Demo Secret App", "version": "2.0.0", "status": "running"})


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json()
    if data.get("password") == ADMIN_PASSWORD:
        token = jwt.encode({"user": data.get("username"), "role": "admin"}, JWT_SECRET)
        return jsonify({"token": token})
    return jsonify({"error": "Unauthorized"}), 401


@app.route("/api/data")
def get_data():
    token = request.headers.get("Authorization", "").replace("Bearer ", "")
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        return jsonify({"user": payload["user"], "data": "sensitive payload here"})
    except jwt.InvalidTokenError:
        return jsonify({"error": "Invalid token"}), 401


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
