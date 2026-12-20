from flask import Flask
from app.api import register_blueprints
from app.config import get_config
from app.errors import register_error_handlers
from app.extensions import db, ma, migrate


def create_app(config_name: str | None = None) -> Flask:
    app = Flask(__name__)
    app.config.from_object(get_config(config_name))

    db.init_app(app)
    ma.init_app(app)

    from app import models  # noqa: F401  (registers models for migrations)

    migrate.init_app(app, db)

    register_blueprints(app)
    register_error_handlers(app)

    return app