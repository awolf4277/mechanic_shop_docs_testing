from flask import Blueprint, send_from_directory
from pathlib import Path
from flask_swagger_ui import get_swaggerui_blueprint

# === Blueprint for serving the swagger.yaml file ===
docs_bp = Blueprint("docs_files", __name__)
static_dir = Path(__file__).parent / "static"

@docs_bp.get("/docs/swagger.yaml")
def swagger_yaml():
    """Serve the OpenAPI (Swagger) YAML spec file."""
    return send_from_directory(static_dir, "swagger.yaml")


# === Swagger UI configuration ===
SWAGGER_URL = "/docs"             # URL where Swagger UI is available
API_URL = "/docs/swagger.yaml"    # Path to the YAML spec

swaggerui_bp = get_swaggerui_blueprint(
    base_url=SWAGGER_URL,
    api_url=API_URL,
    config={
        "app_name": "Mechanic Shop API — Docs & Testing",
        "displayRequestDuration": True,
        "docExpansion": "list",      # Collapsed by default
        "defaultModelsExpandDepth": 1
    }
)


