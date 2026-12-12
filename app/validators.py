"""Validation serveur des formulaires publics."""
from __future__ import annotations

import re
from datetime import date

from .constants import BUDGETS, TIME_SLOTS

PHONE_RE = re.compile(r"^\+?[0-9][0-9\s().-]{7,19}$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]{2,}$")


def _clean(value) -> str:
    return (value or "").strip()


def _phone_valid(value: str) -> bool:
    if not PHONE_RE.match(value):
        return False
    digits = re.sub(r"\D", "", value)
    return 8 <= len(digits) <= 15


def _parse_date(value: str):
    try:
        return date.fromisoformat(value)
    except (ValueError, TypeError):
        return None


def validate_quote(form, service_titles: list[str]) -> tuple[dict, dict]:
    data = {
        "full_name": _clean(form.get("full_name"))[:120],
        "phone": _clean(form.get("phone"))[:30],
        "email": _clean(form.get("email"))[:160],
        "city": _clean(form.get("city"))[:120],
        "project_location": _clean(form.get("project_location"))[:180],
        "service": _clean(form.get("service"))[:120],
        "description": _clean(form.get("description"))[:2000],
        "budget": _clean(form.get("budget"))[:120],
        "desired_start": _clean(form.get("desired_start"))[:10],
        "extra": _clean(form.get("extra"))[:2000],
    }
    errors: dict[str, str] = {}
    honeypot = _clean(form.get("website"))

    if honeypot:
        errors["form"] = "La demande n'a pas pu être vérifiée. Réessayez."
    if len(data["full_name"]) < 2:
        errors["full_name"] = "Indiquez votre nom complet."
    if not _phone_valid(data["phone"]):
        errors["phone"] = "Indiquez un numéro de téléphone valide (8 à 15 chiffres)."
    if data["email"] and not EMAIL_RE.match(data["email"]):
        errors["email"] = "L'adresse e-mail n'est pas valide."
    if len(data["city"]) < 2:
        errors["city"] = "Indiquez votre ville ou commune."
    if data["service"] not in service_titles:
        errors["service"] = "Choisissez un service dans la liste."
    if len(data["description"]) < 10:
        errors["description"] = "Décrivez votre projet en quelques mots (10 caractères minimum)."
    if data["budget"] and data["budget"] not in BUDGETS:
        errors["budget"] = "Choisissez une fourchette de budget valide."
    if data["desired_start"]:
        parsed = _parse_date(data["desired_start"])
        if parsed is None:
            errors["desired_start"] = "La date souhaitée n'est pas valide."
        elif parsed < date.today():
            errors["desired_start"] = "La date souhaitée doit être aujourd'hui ou plus tard."
    if form.get("consent") != "on":
        errors["consent"] = "Vous devez accepter l'utilisation de vos données pour être recontacté."

    return data, errors


def validate_visit(form) -> tuple[dict, dict]:
    data = {
        "full_name": _clean(form.get("full_name"))[:120],
        "phone": _clean(form.get("phone"))[:30],
        "email": _clean(form.get("email"))[:160],
        "site_address": _clean(form.get("site_address"))[:240],
        "preferred_date": _clean(form.get("preferred_date"))[:10],
        "time_slot": _clean(form.get("time_slot"))[:60],
        "purpose": _clean(form.get("purpose"))[:1000],
    }
    errors: dict[str, str] = {}
    honeypot = _clean(form.get("website"))

    if honeypot:
        errors["form"] = "La demande n'a pas pu être vérifiée. Réessayez."
    if len(data["full_name"]) < 2:
        errors["full_name"] = "Indiquez votre nom complet."
    if not _phone_valid(data["phone"]):
        errors["phone"] = "Indiquez un numéro de téléphone valide (8 à 15 chiffres)."
    if data["email"] and not EMAIL_RE.match(data["email"]):
        errors["email"] = "L'adresse e-mail n'est pas valide."
    if len(data["site_address"]) < 5:
        errors["site_address"] = "Indiquez l'adresse du chantier ou du lieu de visite."
    parsed = _parse_date(data["preferred_date"])
    if parsed is None:
        errors["preferred_date"] = "Choisissez une date souhaitée."
    elif parsed < date.today():
        errors["preferred_date"] = "La date souhaitée doit être aujourd'hui ou plus tard."
    if data["time_slot"] not in TIME_SLOTS:
        errors["time_slot"] = "Choisissez une plage horaire."
    if len(data["purpose"]) < 5:
        errors["purpose"] = "Précisez l'objet de la visite (5 caractères minimum)."
    if form.get("consent") != "on":
        errors["consent"] = "Vous devez accepter l'utilisation de vos données pour être recontacté."

    return data, errors
