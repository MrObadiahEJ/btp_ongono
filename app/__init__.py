"""Fabrique de l'application Flask Cameroun BTP Ongono."""
from __future__ import annotations

import os
import secrets
from datetime import datetime
from pathlib import Path

import click
from flask import Flask, abort, render_template, request
from markupsafe import Markup, escape
from werkzeug.security import generate_password_hash

from . import db
from .config import Config
from .constants import (
    BUDGETS,
    PROJECT_CATEGORIES,
    PROJECT_STATUSES,
    QUOTE_STATUSES,
    ROLES,
    SERVICE_CATEGORIES,
    TIME_SLOTS,
    VISIT_STATUSES,
)
from .security import csrf_token, current_user, init_security
from .utils import date_fr, datetime_fr


def _persisted_secret(app: Flask) -> str:
    key_file = Path(app.instance_path) / "secret_key"
    if key_file.exists():
        return key_file.read_text(encoding="utf-8").strip()
    key = secrets.token_hex(32)
    key_file.parent.mkdir(parents=True, exist_ok=True)
    key_file.write_text(key, encoding="utf-8")
    try:
        os.chmod(key_file, 0o600)
    except OSError:
        pass
    return key


def create_app(test_config: dict | None = None) -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    if app.config.get("TRUST_PROXY"):
        from werkzeug.middleware.proxy_fix import ProxyFix

        app.wsgi_app = ProxyFix(
            app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_port=1
        )

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    if not app.config.get("SECRET_KEY"):
        app.config["SECRET_KEY"] = _persisted_secret(app)
    Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)

    db.init_app(app)
    init_security(app)

    from .admin import bp as admin_bp
    from .public import bp as public_bp

    app.register_blueprint(public_bp)
    app.register_blueprint(admin_bp)

    # --- Filtres de template -------------------------------------------------
    @app.template_filter("paragraphs")
    def paragraphs_filter(text: str) -> Markup:
        blocks = [block.strip() for block in (text or "").split("\n\n") if block.strip()]
        html = "".join(
            f"<p>{str(escape(block)).replace(chr(10), '<br>')}</p>" for block in blocks
        )
        return Markup(html)

    @app.template_filter("lines")
    def lines_filter(text: str) -> list[str]:
        return [line.strip() for line in (text or "").splitlines() if line.strip()]

    @app.template_filter("digits")
    def digits_filter(value: str) -> str:
        return "".join(character for character in (value or "") if character.isdigit())

    app.jinja_env.filters["datefr"] = date_fr
    app.jinja_env.filters["datetimefr"] = datetime_fr

    # --- Variables globales de template -------------------------------------
    @app.context_processor
    def inject_globals():
        return {
            "site": db.get_settings(),
            "current_user": current_user(),
            "csrf_token": csrf_token,
            "current_year": datetime.now().year,
            "show_demo_banner": app.config.get("SHOW_DEMO_BANNER", True),
            "QUOTE_STATUSES": QUOTE_STATUSES,
            "VISIT_STATUSES": VISIT_STATUSES,
            "PROJECT_STATUSES": PROJECT_STATUSES,
            "TIME_SLOTS": TIME_SLOTS,
            "BUDGETS": BUDGETS,
            "ROLES": ROLES,
            "SERVICE_CATEGORIES": SERVICE_CATEGORIES,
            "PROJECT_CATEGORIES": PROJECT_CATEGORIES,
        }

    # --- En-têtes de sécurité ------------------------------------------------
    @app.after_request
    def security_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault(
            "Permissions-Policy", "geolocation=(), microphone=(), camera=()"
        )
        if app.config.get("SESSION_COOKIE_SECURE"):
            response.headers.setdefault(
                "Strict-Transport-Security", "max-age=31536000; includeSubDomains"
            )
        return response

    # --- Gestion des erreurs -------------------------------------------------
    def render_error(code: int, title: str, message: str):
        return (
            render_template(
                "public/error.html", code=code, title=title, message=message
            ),
            code,
        )

    @app.errorhandler(400)
    def bad_request(error):
        return render_error(
            400,
            "Requête invalide",
            getattr(error, "description", "La requête n'a pas pu être traitée."),
        )

    @app.errorhandler(403)
    def forbidden(_error):
        return render_error(
            403,
            "Accès refusé",
            "Vous n'avez pas les droits nécessaires pour consulter cette page.",
        )

    @app.errorhandler(404)
    def not_found(_error):
        return render_error(
            404,
            "Page introuvable",
            "La page demandée n'existe pas ou a été déplacée.",
        )

    @app.errorhandler(413)
    def too_large(_error):
        return render_error(
            413,
            "Fichier trop volumineux",
            "La requête dépasse la taille autorisée. Réduisez la taille de l'image "
            "et réessayez (6 Mo maximum).",
        )

    @app.errorhandler(500)
    def server_error(_error):
        return render_error(
            500,
            "Erreur interne",
            "Une erreur inattendue est survenue. Réessayez dans un instant.",
        )

    # --- Commandes CLI -------------------------------------------------------
    @app.cli.command("init-db")
    @click.option("--force", is_flag=True, help="Supprime et recrée les tables.")
    def init_db_command(force: bool) -> None:
        """Initialise la base et les contenus de départ."""
        db.init_db(force=force)
        click.echo("Base initialisée.")

    @app.cli.command("create-user")
    @click.option("--name", prompt="Nom complet")
    @click.option("--email", prompt="Adresse e-mail")
    @click.option("--role", type=click.Choice(list(ROLES)), default="gestionnaire")
    @click.password_option()
    def create_user_command(name: str, email: str, role: str, password: str) -> None:
        """Crée un utilisateur d'administration."""
        email = email.strip().lower()
        if db.query_one("SELECT id FROM users WHERE email = ?", (email,)):
            raise click.ClickException("Un compte utilise déjà cette adresse e-mail.")
        if len(password) < 8:
            raise click.ClickException("Le mot de passe doit contenir au moins 8 caractères.")
        db.execute(
            "INSERT INTO users(name, email, password_hash, role) VALUES (?, ?, ?, ?)",
            (name.strip(), email, generate_password_hash(password), role),
        )
        click.echo(f"Compte créé pour {email} ({role}).")

    @app.cli.command("reset-password")
    @click.option("--email", prompt="Adresse e-mail")
    @click.password_option()
    def reset_password_command(email: str, password: str) -> None:
        """Réinitialise le mot de passe d'un compte."""
        email = email.strip().lower()
        user = db.query_one("SELECT id FROM users WHERE email = ?", (email,))
        if user is None:
            raise click.ClickException("Aucun compte ne correspond à cette adresse.")
        if len(password) < 8:
            raise click.ClickException("Le mot de passe doit contenir au moins 8 caractères.")
        db.execute(
            "UPDATE users SET password_hash = ? WHERE id = ?",
            (generate_password_hash(password), user["id"]),
        )
        click.echo("Mot de passe mis à jour.")

    # --- Initialisation au démarrage ----------------------------------------
    with app.app_context():
        db.ensure_initialized()

    return app
