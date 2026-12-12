"""Fonctions utilitaires : slugs, références, images, dates."""
from __future__ import annotations

import re
import secrets
import unicodedata
import uuid
from datetime import date, datetime, timezone
from pathlib import Path

from flask import current_app
from werkzeug.utils import secure_filename

_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"


def slugify(value: str) -> str:
    """Transforme un titre en slug ASCII lisible."""
    value = unicodedata.normalize("NFKD", value or "")
    value = value.encode("ascii", "ignore").decode("ascii")
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value).strip("-").lower()
    return value[:80] or "element"


def unique_slug(conn, table: str, base: str, exclude_id: int | None = None) -> str:
    """Retourne un slug unique dans la table indiquée."""
    if table not in {"services", "projects"}:
        raise ValueError("table non autorisée")
    base = slugify(base)
    candidate = base
    counter = 2
    while True:
        if exclude_id is None:
            row = conn.execute(
                f"SELECT id FROM {table} WHERE slug = ?", (candidate,)
            ).fetchone()
        else:
            row = conn.execute(
                f"SELECT id FROM {table} WHERE slug = ? AND id != ?",
                (candidate, exclude_id),
            ).fetchone()
        if row is None:
            return candidate
        candidate = f"{base}-{counter}"
        counter += 1


def generate_reference(prefix: str) -> str:
    """Référence lisible du type DEV-20261212-K7QP."""
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    suffix = "".join(secrets.choice(_ALPHABET) for _ in range(4))
    return f"{prefix}-{stamp}-{suffix}"


def _looks_like_image(head: bytes, ext: str) -> bool:
    if ext == "jpg" or ext == "jpeg":
        return head.startswith(b"\xff\xd8\xff")
    if ext == "png":
        return head.startswith(b"\x89PNG\r\n\x1a\n")
    if ext == "webp":
        return len(head) >= 12 and head[:4] == b"RIFF" and head[8:12] == b"WEBP"
    return False


def save_image(file_storage) -> str:
    """Valide et enregistre une image téléversée. Retourne son URL /media/..."""
    if file_storage is None or not file_storage.filename:
        return ""
    original = secure_filename(file_storage.filename)
    if "." not in original:
        raise ValueError("Le fichier image n'a pas d'extension reconnue.")
    ext = original.rsplit(".", 1)[1].lower()
    allowed = current_app.config["ALLOWED_IMAGE_EXTENSIONS"]
    if ext not in allowed:
        raise ValueError(
            "Format d'image non autorisé. Formats acceptés : "
            + ", ".join(sorted(allowed))
            + "."
        )
    stream = file_storage.stream
    stream.seek(0, 2)
    size = stream.tell()
    stream.seek(0)
    if size > current_app.config["MAX_IMAGE_SIZE"]:
        raise ValueError("L'image dépasse 5 Mo. Réduisez sa taille avant de l'envoyer.")

    head = stream.read(16)
    stream.seek(0)
    if not _looks_like_image(head, ext):
        raise ValueError("Le contenu du fichier ne correspond pas à une image valide.")

    upload_folder = Path(current_app.config["UPLOAD_FOLDER"])
    upload_folder.mkdir(parents=True, exist_ok=True)
    name = f"{uuid.uuid4().hex}.{ext}"
    destination = upload_folder / name
    file_storage.save(destination)
    return f"/media/{name}"


def delete_upload(url: str) -> None:
    """Supprime une image téléversée gérée par l'application."""
    if not url or not url.startswith("/media/"):
        return
    name = url.removeprefix("/media/")
    if not name or "/" in name or "\\" in name:
        return
    path = Path(current_app.config["UPLOAD_FOLDER"]) / name
    try:
        path.unlink(missing_ok=True)
    except OSError:
        pass


_FRENCH_MONTHS = [
    "janvier", "février", "mars", "avril", "mai", "juin",
    "juillet", "août", "septembre", "octobre", "novembre", "décembre",
]


def date_fr(value: str, fallback: str = "—") -> str:
    """Formate une date ISO (YYYY-MM-DD) en français."""
    if not value:
        return fallback
    try:
        parsed = date.fromisoformat(value[:10])
    except (ValueError, TypeError):
        return value
    return f"{parsed.day} {_FRENCH_MONTHS[parsed.month - 1]} {parsed.year}"


def datetime_fr(value: str, fallback: str = "—") -> str:
    """Formate un horodatage ISO en date/heure française courte."""
    if not value:
        return fallback
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (ValueError, TypeError):
        return value
    return parsed.strftime("%d/%m/%Y à %H:%M")


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
