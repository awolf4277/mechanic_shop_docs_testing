from flask import Blueprint, jsonify, request

bp = Blueprint("inventory", __name__, url_prefix="/inventory")

@bp.get("/")
def get_inventory():
    return jsonify([]), 200

@bp.post("/")
def create_inventory():
    data = request.get_json()
    if not data or "name" not in data or "price" not in data:
        return jsonify({"error": "Missing fields"}), 400
    return jsonify(data), 201
