from flask import Flask

from .config import Config
from .extensions import api, db, jwt, migrate


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    api.init_app(app)

    # Register blueprints here. Each module adds its own file in app/routes/.
    from .routes.health import bp as health_bp

    api.register_blueprint(health_bp)

    return app
