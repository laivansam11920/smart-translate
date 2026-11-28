from flask import Flask

from .core.config import Config
from .routes import register_blueprints


def create_app() -> Flask:
    """

    :return: app
    """

    app = Flask(__name__)
    app.config.from_object(Config)
    register_blueprints(app)

    return app
