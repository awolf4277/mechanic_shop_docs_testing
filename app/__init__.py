from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_caching import Cache
from jose import jwt
import os

db = SQLAlchemy()
cache = Cache()
limiter = Limiter(key_func=get_remote_address, default_limits=["50 per hour"])  # overridden by env if provided

def create_app():
    app = Flask(__name__)
    # Config
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///dev.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-change-me")
    app.config["CACHE_TYPE"] = os.getenv("CACHE_TYPE", "SimpleCache")
    app.config["CACHE_DEFAULT_TIMEOUT"] = int(os.getenv("CACHE_DEFAULT_TIMEOUT", "60"))

    # Init
    db.init_app(app)
    cache.init_app(app)
    limiter.init_app(app)

    # Routes
    @app.get("/health")
    def health():
        return jsonify({"ok": True, "service": "mechanic_shop_api_advanced", "message": "running"}), 200

    # Very simple demo login (returns JWT for any email/password)
    @app.post("/customers/login")
    @limiter.limit("5 per minute")  # demonstrate ratelimit
    def login():
        payload = request.get_json(silent=True) or {}
        email = payload.get("email") or "user@example.com"
        token = jwt.encode({"sub": email}, app.config["SECRET_KEY"], algorithm="HS256")
        return jsonify({"access_token": token})

    # Cached example
    @app.get("/mechanics/top")
    @cache.cached(timeout=30)  # demonstrate caching
    def mechanics_top():
        return jsonify({"top": [{"name": "Alex"}, {"name": "Riley"}], "cached": True})

    # Register blueprints
    from .blueprints.inventory import inventory_bp
    # ⬇️ Import both the raw file-serving docs_bp and the Swagger-UI blueprint
    from .docs import docs_bp, swaggerui_bp

    app.register_blueprint(inventory_bp)
    # Serves /docs/swagger.yaml (the spec file)
    app.register_blueprint(docs_bp)
    # Mounts Swagger-UI at /docs
    app.register_blueprint(swaggerui_bp, url_prefix="/docs")

    with app.app_context():
        db.create_all()
    return app

