from flask import Blueprint, jsonify

bp = Blueprint("customers", __name__, url_prefix="/customers")

@bp.get("/")
def list_customers():
    return jsonify({"items": [], "meta": {"page": 1, "per_page": 10, "total": 0}}), 200
