from flask import Blueprint, jsonify, request

bp = Blueprint("service_tickets", __name__, url_prefix="/service-tickets")

@bp.put("/<int:ticket_id>/edit")
def edit_ticket(ticket_id):
    data = request.get_json()
    if not data:
        return jsonify({"error": "Missing request body"}), 400
    return jsonify({"id": ticket_id, "status": "updated"}), 200

