"""Intentionally insecure training sample. DO NOT deploy or expose to the internet."""
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB = "training.db"

@app.get("/user")
def get_user():
    # INTENTIONAL SQL injection: user-controlled input is concatenated into SQL.
    username = request.args.get("name", "")
    conn = sqlite3.connect(DB)
    query = "SELECT username, email FROM users WHERE username = '" + username + "'"
    rows = conn.execute(query).fetchall()
    conn.close()
    return jsonify(rows)

@app.post("/login")
def login():
    # INTENTIONAL weak design: compares a plaintext password.
    data = request.get_json(silent=True) or {}
    username = data.get("username", "")
    password = data.get("password", "")
    conn = sqlite3.connect(DB)
    row = conn.execute(
        "SELECT username FROM users WHERE username = ? AND password = ?",
        (username, password)
    ).fetchone()
    conn.close()
    return jsonify({"authenticated": bool(row)})

if __name__ == "__main__":
    app.run(debug=True)
