from flask import Blueprint, send_from_directory
from pathlib import Path

docs_bp = Blueprint("docs", __name__, url_prefix="/docs")
static_dir = Path(__file__).parent / "static"

@docs_bp.get("")
def redoc_index():
    return send_from_directory(static_dir, "index.html")

@docs_bp.get("/swagger.yaml")
def swagger_yaml():
    return send_from_directory(static_dir, "swagger.yaml")
