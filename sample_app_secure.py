"""Safer illustrative version. Add production authentication/session controls before deployment."""
from flask import Flask, request, jsonify
import sqlite3
from werkzeug.security import check_password_hash

app = Flask(__name__)
DB = "training.db"

def connect():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/user")
def get_user():
    username = request.args.get("name", "").strip()
    if not username or len(username) > 80:
        return jsonify({"error": "Invalid username"}), 400
    with connect() as conn:
        row = conn.execute(
            "SELECT username, email FROM users WHERE username = ?",
            (username,)
        ).fetchone()
    return (jsonify(dict(row)), 200) if row else (jsonify({"error": "Not found"}), 404)

@app.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    username = str(data.get("username", "")).strip()
    password = str(data.get("password", ""))
    if not username or not password or len(username) > 80 or len(password) > 256:
        return jsonify({"error": "Invalid credentials"}), 400
    with connect() as conn:
        row = conn.execute(
            "SELECT username, password_hash FROM users WHERE username = ?",
            (username,)
        ).fetchone()
    valid = bool(row and check_password_hash(row["password_hash"], password))
    # Avoid revealing whether the username exists.
    return jsonify({"authenticated": valid}), (200 if valid else 401)

if __name__ == "__main__":
    # Debug must remain disabled outside local development.
    app.run(debug=False)
