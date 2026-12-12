"""Sécurité : session, CSRF, contrôle d'accès et limitation de débit."""
from __future__ import annotations

import hmac
import secrets
import time
from collections import deque
from functools import wraps
from urllib.parse import urlsplit

from flask import (
    abort,
    current_app,
    g,
    redirect,
    request,
    session,
    url_for,
)

from . import db

_ATTEMPTS: dict[str, deque[float]] = {}


def init_security(app) -> None:
    app.before_request(load_user)
    app.before_request(protect_csrf)
    app.jinja_env.globals["csrf_token"] = csrf_token


def load_user() -> None:
    g.user = None
    user_id = session.get("user_id")
    if not user_id:
        return
    user = db.query_one(
        "SELECT id, name, email, role, active FROM users WHERE id = ? AND active = 1",
        (user_id,),
    )
    if user is None:
        session.pop("user_id", None)
        return
    g.user = user


def current_user():
    return getattr(g, "user", None)


def csrf_token() -> str:
    token = session.get("_csrf")
    if not token:
        token = secrets.token_urlsafe(32)
        session["_csrf"] = token
    return token


def protect_csrf() -> None:
    if request.method not in {"POST", "PUT", "PATCH", "DELETE"}:
        return
    if not current_app.config.get("CSRF_ENABLED", True):
        return
    expected = session.get("_csrf")
    supplied = request.form.get("_csrf") or request.headers.get("X-CSRF-Token", "")
    if not expected or not supplied or not hmac.compare_digest(expected, supplied):
        abort(
            400,
            description=(
                "Jeton de sécurité invalide ou expiré. Rechargez la page puis "
                "réessayez."
            ),
        )


def rate_limited(bucket: str, limit: int, window_seconds: int) -> bool:
    """Retourne True si le quota est dépassé pour l'adresse courante.

    Implémentation en mémoire, adaptée à un déploiement mono-processus. En
    production multi-processus, compléter par une limitation au niveau du
    reverse proxy.
    """
    identity = request.remote_addr or "inconnu"
    key = f"{bucket}:{identity}"
    now = time.monotonic()
    attempts = _ATTEMPTS.setdefault(key, deque())
    while attempts and now - attempts[0] > window_seconds:
        attempts.popleft()
    if len(attempts) >= limit:
        return True
    attempts.append(now)
    return False


def clear_rate(bucket: str) -> None:
    identity = request.remote_addr or "inconnu"
    _ATTEMPTS.pop(f"{bucket}:{identity}", None)


def safe_next(target: str | None) -> str | None:
    """N'autorise une redirection post-connexion que vers /admin/."""
    if not target:
        return None
    parts = urlsplit(target)
    if parts.scheme or parts.netloc:
        return None
    if not target.startswith("/admin/"):
        return None
    return target


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if current_user() is None:
            return redirect(url_for("admin.login", next=request.full_path.rstrip("?")))
        return view(*args, **kwargs)

    return wrapped


def role_required(*roles: str):
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            user = current_user()
            if user is None:
                return redirect(
                    url_for("admin.login", next=request.full_path.rstrip("?"))
                )
            if user["role"] not in roles:
                abort(403)
            return view(*args, **kwargs)

        return wrapped

    return decorator
