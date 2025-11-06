from flask import Blueprint, request, jsonify, current_app
from jose import jwt, JWTError

inventory_bp = Blueprint("inventory", __name__, url_prefix="/inventory")

# simple in-memory store for demo
STORE = {}
SEQ = {"id": 1}

def _require_bearer():
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return None
    token = auth.split(" ", 1)[1]
    try:
        payload = jwt.decode(token, current_app.config["SECRET_KEY"], algorithms=["HS256"])
        return payload.get("sub")
    except JWTError:
        return None

@inventory_bp.get("")
def list_items():
    user = _require_bearer()
    if not user:
        return jsonify({"error": "unauthorized"}), 401
    return jsonify(list(STORE.values()))

@inventory_bp.post("")
def create_item():
    user = _require_bearer()
    if not user:
        return jsonify({"error": "unauthorized"}), 401
    data = request.get_json() or {}
    item_id = SEQ["id"]; SEQ["id"] += 1
    item = {"id": item_id, "sku": data.get("sku"), "name": data.get("name"), "qty": data.get("qty", 0)}
    STORE[item_id] = item
    return jsonify(item), 201

@inventory_bp.put("/<int:item_id>")
def update_item(item_id):
    user = _require_bearer()
    if not user:
        return jsonify({"error": "unauthorized"}), 401
    item = STORE.get(item_id)
    if not item:
        return jsonify({"error": "not found"}), 404
    data = request.get_json() or {}
    item.update({k: v for k, v in data.items() if k in ("sku", "name", "qty")})
    return jsonify(item)

@inventory_bp.delete("/<int:item_id>")
def delete_item(item_id):
    user = _require_bearer()
    if not user:
        return jsonify({"error": "unauthorized"}), 401
    if item_id in STORE:
        del STORE[item_id]
        return "", 204
    return jsonify({"error": "not found"}), 404
