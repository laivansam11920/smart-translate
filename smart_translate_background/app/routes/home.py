from flask import Blueprint

__all__ = ["home_bp"]

home_bp = Blueprint("home", __name__)


@home_bp.route("/")
def home():
    return "Hello World"
