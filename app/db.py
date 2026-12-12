"""Accès SQLite et initialisation de la base."""
from __future__ import annotations

import sqlite3
from pathlib import Path

from flask import current_app, g
from werkzeug.security import generate_password_hash

from .seed_data import SEED_PROJECTS, SEED_SERVICES, SEED_SETTINGS
from .utils import slugify


def get_db() -> sqlite3.Connection:
    if "db" not in g:
        path = Path(current_app.config["DATABASE"])
        path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(path, detect_types=sqlite3.PARSE_DECLTYPES)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("PRAGMA journal_mode = WAL")
        g.db = connection
    return g.db


def close_db(_exception=None) -> None:
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


def query(sql: str, args=()) -> list[sqlite3.Row]:
    cursor = get_db().execute(sql, args)
    rows = cursor.fetchall()
    cursor.close()
    return rows


def query_one(sql: str, args=()):
    cursor = get_db().execute(sql, args)
    row = cursor.fetchone()
    cursor.close()
    return row


def execute(sql: str, args=()) -> int:
    connection = get_db()
    cursor = connection.execute(sql, args)
    connection.commit()
    last_id = cursor.lastrowid
    cursor.close()
    return last_id


def get_settings() -> dict[str, str]:
    try:
        rows = query("SELECT key, value FROM settings")
    except sqlite3.OperationalError:
        return {}
    return {row["key"]: row["value"] for row in rows}


def save_settings(values: dict[str, str]) -> None:
    connection = get_db()
    connection.executemany(
        "INSERT INTO settings(key, value) VALUES (?, ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        [(key, value or "") for key, value in values.items()],
    )
    connection.commit()


def log_activity(action: str, entity: str = "", entity_id: str = "", detail: str = "") -> None:
    user_id = None
    user = getattr(g, "user", None)
    if user is not None:
        user_id = user["id"]
    try:
        execute(
            "INSERT INTO activity_log(user_id, action, entity, entity_id, detail) "
            "VALUES (?, ?, ?, ?, ?)",
            (user_id, action, entity, str(entity_id), detail[:500]),
        )
    except sqlite3.Error:
        # Le journal ne doit jamais faire échouer une action métier.
        pass


def seed_db() -> None:
    connection = get_db()

    for key, value in SEED_SETTINGS.items():
        connection.execute(
            "INSERT OR IGNORE INTO settings(key, value) VALUES (?, ?)", (key, value)
        )

    if connection.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        connection.execute(
            "INSERT INTO users(name, email, password_hash, role) VALUES (?, ?, ?, 'admin')",
            (
                current_app.config["SEED_ADMIN_NAME"],
                current_app.config["SEED_ADMIN_EMAIL"].strip().lower(),
                generate_password_hash(current_app.config["ADMIN_PASSWORD"]),
            ),
        )

    if connection.execute("SELECT COUNT(*) FROM services").fetchone()[0] == 0:
        for service in SEED_SERVICES:
            connection.execute(
                "INSERT INTO services(slug, title, category, short_description, "
                "long_description, features, image, sort_order) "
                "VALUES (:slug, :title, :category, :short_description, "
                ":long_description, :features, :image, :sort_order)",
                service,
            )

    if connection.execute("SELECT COUNT(*) FROM projects").fetchone()[0] == 0:
        for project in SEED_PROJECTS:
            connection.execute(
                "INSERT INTO projects(slug, title, category, location, period, "
                "status, description, image, is_demo) VALUES (:slug, :title, "
                ":category, :location, :period, :status, :description, :image, :is_demo)",
                project,
            )

    connection.commit()


def init_db(force: bool = False) -> None:
    connection = get_db()
    if force:
        for table in (
            "activity_log", "settings", "visit_requests", "quote_requests",
            "projects", "services", "users",
        ):
            connection.execute(f"DROP TABLE IF EXISTS {table}")
        connection.commit()
    with current_app.open_resource("schema.sql") as schema_file:
        connection.executescript(schema_file.read().decode("utf-8"))
    connection.commit()
    seed_db()


def ensure_initialized() -> None:
    """Crée le schéma et les contenus initiaux au premier démarrage."""
    connection = get_db()
    row = connection.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'users'"
    ).fetchone()
    if row is None:
        init_db()


def init_app(app) -> None:
    app.teardown_appcontext(close_db)
