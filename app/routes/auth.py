from flask import Blueprint, jsonify, request

bp = Blueprint("auth", __name__, url_prefix="/customers")

@bp.post("/login")
def login():
    data = request.get_json()
    if not data or "email" not in data or "password" not in data:
        return jsonify({"error": "Missing email or password"}), 400
    if data["email"] == "user@example.com" and data["password"] == "secret":
        return jsonify({"access_token": "fake-jwt-token"}), 200
    return jsonify({"error": "Invalid credentials"}), 401
