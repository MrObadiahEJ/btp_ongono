"""Notifications de nouvelles demandes (journal local + e-mail facultatif)."""
from __future__ import annotations

import smtplib
from datetime import datetime, timezone
from email.message import EmailMessage
from pathlib import Path

from flask import current_app

from . import db


def _log(subject: str, body: str) -> None:
    path = Path(current_app.instance_path) / "notifications.log"
    path.parent.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with path.open("a", encoding="utf-8") as handle:
        handle.write(f"\n[{stamp}] {subject}\n{body}\n{'-' * 60}\n")


def _send(to_address: str, subject: str, body: str) -> None:
    host = current_app.config.get("SMTP_HOST")
    if not host or not to_address:
        return
    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = current_app.config.get("SMTP_FROM", "site@localhost")
    message["To"] = to_address
    message.set_content(body)
    port = int(current_app.config.get("SMTP_PORT", 587))
    try:
        with smtplib.SMTP(host, port, timeout=10) as smtp:
            if current_app.config.get("SMTP_USE_TLS", True):
                smtp.starttls()
            user = current_app.config.get("SMTP_USER")
            password = current_app.config.get("SMTP_PASSWORD")
            if user:
                smtp.login(user, password or "")
            smtp.send_message(message)
    except Exception as exc:  # pragma: no cover - dépend du fournisseur
        _log("ERREUR SMTP", f"Impossible d'envoyer « {subject} » : {exc}")


def _notify(subject: str, body: str) -> None:
    settings = db.get_settings()
    recipient = settings.get("notify_email") or current_app.config.get("NOTIFY_EMAIL", "")
    _log(subject, body)
    _send(recipient, subject, body)


def notify_new_quote(data: dict, reference: str) -> None:
    subject = f"[Devis] {reference} — {data['full_name']}"
    body = "\n".join(
        [
            "Nouvelle demande de devis reçue sur le site.",
            "",
            f"Référence : {reference}",
            f"Nom : {data['full_name']}",
            f"Téléphone : {data['phone']}",
            f"E-mail : {data['email'] or '—'}",
            f"Ville / commune : {data['city']}",
            f"Localisation du projet : {data['project_location'] or '—'}",
            f"Service : {data['service']}",
            f"Budget indicatif : {data['budget'] or '—'}",
            f"Démarrage souhaité : {data['desired_start'] or '—'}",
            "",
            "Description :",
            data["description"],
            "",
            f"Informations complémentaires : {data['extra'] or '—'}",
            "",
            "À traiter dans l'espace d'administration.",
        ]
    )
    _notify(subject, body)


def notify_new_visit(data: dict, reference: str) -> None:
    subject = f"[Visite] {reference} — {data['full_name']}"
    body = "\n".join(
        [
            "Nouvelle demande de visite de chantier reçue sur le site.",
            "Rappel : la date est une préférence, elle doit être confirmée manuellement.",
            "",
            f"Référence : {reference}",
            f"Nom : {data['full_name']}",
            f"Téléphone : {data['phone']}",
            f"E-mail : {data['email'] or '—'}",
            f"Adresse du chantier : {data['site_address']}",
            f"Date souhaitée : {data['preferred_date']}",
            f"Plage horaire : {data['time_slot']}",
            "",
            "Objet de la visite :",
            data["purpose"],
            "",
            "À traiter dans l'espace d'administration.",
        ]
    )
    _notify(subject, body)
