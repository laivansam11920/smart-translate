from .home import *

from flask import Flask, Blueprint

__all__ = ["register_blueprints"]


def register_blueprints(app: Flask) -> None:

    _list_blueprints: list[Blueprint] = [
        home_bp,
    ]

    for bp in _list_blueprints:
        app.register_blueprint(bp)
