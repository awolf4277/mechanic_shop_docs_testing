from flask import Blueprint, jsonify
from app.extensions import cache, limiter

bp = Blueprint("mechanics", __name__, url_prefix="/mechanics")

@bp.get("/top")
@cache.cached(timeout=60)
@limiter.limit("30/minute")
def top_mechanics():
    return jsonify([]), 200
