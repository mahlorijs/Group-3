"""Local Event and Volunteer Management Platform - Flask application factory."""
import os
from flask import Flask


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-only")
    app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024  # 2 MB logo upload limit

    from .routes import main, auth, events, signups, attendance, notifications, organiser, admin
    for module in (main, auth, events, signups, attendance, notifications, organiser, admin):
        app.register_blueprint(module.bp)

    return app
