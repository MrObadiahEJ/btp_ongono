"""Configuration de l'application Cameroun BTP Ongono."""
from __future__ import annotations

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INSTANCE_DIR = BASE_DIR / "instance"


def _env_bool(name: str, default: bool = False) -> bool:
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


class Config:
    """Configuration par défaut, surchargeable par variables d'environnement."""

    # Sécurité / sessions
    SECRET_KEY = os.environ.get("SECRET_KEY") or ""
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = _env_bool("SESSION_COOKIE_SECURE", False)
    PERMANENT_SESSION_LIFETIME = 60 * 60 * 8  # 8 heures
    CSRF_ENABLED = True

    # Données
    DATABASE = os.environ.get("DATABASE_PATH") or str(INSTANCE_DIR / "btp_ongono.sqlite3")
    UPLOAD_FOLDER = os.environ.get("UPLOAD_FOLDER") or str(INSTANCE_DIR / "uploads")
    MAX_CONTENT_LENGTH = 6 * 1024 * 1024  # 6 Mo par requête
    MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5 Mo par image
    ALLOWED_IMAGE_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}

    # Site
    SITE_NAME = "Cameroun BTP Ongono"
    SITE_URL = os.environ.get("SITE_URL", "").rstrip("/")
    SHOW_DEMO_BANNER = _env_bool("SHOW_DEMO_BANNER", True)

    # Reverse proxy (Caddy/Nginx) : fait confiance aux en-têtes X-Forwarded-*
    TRUST_PROXY = _env_bool("TRUST_PROXY", False)

    # Compte administrateur initial
    SEED_ADMIN_EMAIL = os.environ.get("SEED_ADMIN_EMAIL", "admin@btp-ongono.cm")
    SEED_ADMIN_NAME = os.environ.get("SEED_ADMIN_NAME", "Administrateur")
    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "Ongono2026!")

    # Notifications
    NOTIFY_EMAIL = os.environ.get("NOTIFY_EMAIL", "contact@btp-ongono.cm")
    SMTP_HOST = os.environ.get("SMTP_HOST", "")
    SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))
    SMTP_USER = os.environ.get("SMTP_USER", "")
    SMTP_PASSWORD = os.environ.get("SMTP_PASSWORD", "")
    SMTP_USE_TLS = _env_bool("SMTP_USE_TLS", True)
    SMTP_FROM = os.environ.get("SMTP_FROM", "site@btp-ongono.cm")

    # Pagination admin
    ADMIN_PAGE_SIZE = 15
