from flask_smorest import Blueprint

bp = Blueprint("health", __name__, url_prefix="/health", description="Health check")


@bp.route("")
def health():
    return {"status": "ok"}
