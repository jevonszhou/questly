import os

from flask import (Blueprint, current_app, g, jsonify, redirect, request,
                   render_template, send_from_directory, url_for)

from ..db import get_db
from ..models import has_any_parent, list_kids
from ..i18n import LANGUAGES
from .helpers import safe_next

bp = Blueprint("public", __name__)


@bp.post("/language")
def language():
    locale = request.form.get("locale", "")
    if locale and locale not in LANGUAGES:
        return "Invalid language", 400
    response = redirect(safe_next(url_for("public.index")))
    if locale:
        response.set_cookie("questly_locale", locale, max_age=365 * 24 * 60 * 60,
                            httponly=True, samesite="Lax",
                            secure=current_app.config["SESSION_COOKIE_SECURE"])
    else:
        response.delete_cookie("questly_locale")
    return response


@bp.get("/")
def index():
    db = get_db()
    if not has_any_parent(db):
        return redirect(url_for("auth.setup"))
    if g.user:
        return redirect(url_for("parent.dashboard") if g.user["role"] == "parent"
                        else url_for("kid.home"))
    return redirect(url_for("public.who"))


@bp.get("/who")
def who():
    db = get_db()
    if not has_any_parent(db):
        return redirect(url_for("auth.setup"))
    return render_template("auth/who.html", kids=list_kids(db))


@bp.get("/favicon.ico")
def favicon():
    """Browsers ask for this regardless of the <link> tags; answer it so the
    logs stay clean."""
    return send_from_directory(
        os.path.join(current_app.root_path, "static", "icons"),
        "favicon-32.png",
        mimetype="image/png",
    )


@bp.get("/healthz")
def healthz():
    try:
        get_db().command("ping")
    except Exception:  # pragma: no cover - never expose database details
        return jsonify(status="degraded"), 503
    return jsonify(status="ok")


@bp.get("/service-worker.js")
def service_worker():
    response = send_from_directory(
        os.path.join(current_app.root_path, "static"), "service-worker.js",
        mimetype="application/javascript",
    )
    response.headers["Cache-Control"] = "no-cache"
    response.headers["Service-Worker-Allowed"] = "/"
    return response
