"""Routes publiques : vitrine, services, réalisations, formulaires, SEO, PWA."""
from __future__ import annotations

import re
import sqlite3

from flask import (
    Blueprint,
    Response,
    abort,
    current_app,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    send_from_directory,
    url_for,
)

from . import db
from .notifications import notify_new_quote, notify_new_visit
from .security import rate_limited
from .utils import generate_reference
from .validators import validate_quote, validate_visit

bp = Blueprint("public", __name__)

REFERENCE_RE = re.compile(r"^(DEV|VIS)-\d{8}-[A-Z0-9]{4}$")


def _published_services() -> list[sqlite3.Row]:
    return db.query(
        "SELECT * FROM services WHERE published = 1 ORDER BY sort_order, id"
    )


def _service_titles() -> list[str]:
    return [row["title"] for row in _published_services()] + ["Autre / à préciser"]


def _insert_with_reference(table: str, prefix: str, values: dict) -> str:
    for _ in range(6):
        reference = generate_reference(prefix)
        payload = {"reference": reference, **values}
        columns = ", ".join(payload)
        placeholders = ", ".join("?" for _ in payload)
        try:
            db.execute(
                f"INSERT INTO {table} ({columns}) VALUES ({placeholders})",
                tuple(payload.values()),
            )
            return reference
        except sqlite3.IntegrityError:
            continue
    raise RuntimeError("Impossible de générer une référence unique.")


@bp.route("/")
def home():
    services = _published_services()
    projects = db.query(
        "SELECT * FROM projects WHERE published = 1 ORDER BY id DESC LIMIT 3"
    )
    demo_projects = any(project["is_demo"] for project in projects)
    return render_template(
        "public/home.html",
        services=services,
        projects=projects,
        demo_projects=demo_projects,
    )


@bp.route("/a-propos")
def about():
    return render_template("public/about.html")


@bp.route("/services")
def services():
    all_services = _published_services()
    categories = sorted({row["category"] for row in all_services})
    selected = request.args.get("categorie", "").strip()
    if selected and selected not in categories:
        selected = ""
    filtered = [row for row in all_services if not selected or row["category"] == selected]
    return render_template(
        "public/services.html",
        services=filtered,
        categories=categories,
        selected=selected,
    )


@bp.route("/services/<slug>")
def service_detail(slug: str):
    service = db.query_one(
        "SELECT * FROM services WHERE slug = ? AND published = 1", (slug,)
    )
    if service is None:
        abort(404)
    others = db.query(
        "SELECT * FROM services WHERE published = 1 AND id != ? "
        "ORDER BY sort_order, id LIMIT 4",
        (service["id"],),
    )
    return render_template(
        "public/service_detail.html", service=service, others=others
    )


@bp.route("/realisations")
def projects():
    all_projects = db.query(
        "SELECT * FROM projects WHERE published = 1 ORDER BY id DESC"
    )
    categories = sorted({row["category"] for row in all_projects})
    selected_category = request.args.get("categorie", "").strip()
    selected_status = request.args.get("statut", "").strip()
    if selected_category and selected_category not in categories:
        selected_category = ""
    if selected_status not in {"", "termine", "en_cours"}:
        selected_status = ""
    filtered = [
        row
        for row in all_projects
        if (not selected_category or row["category"] == selected_category)
        and (not selected_status or row["status"] == selected_status)
    ]
    return render_template(
        "public/projects.html",
        projects=filtered,
        categories=categories,
        selected_category=selected_category,
        selected_status=selected_status,
        demo_projects=any(row["is_demo"] for row in all_projects),
    )


@bp.route("/realisations/<slug>")
def project_detail(slug: str):
    project = db.query_one(
        "SELECT * FROM projects WHERE slug = ? AND published = 1", (slug,)
    )
    if project is None:
        abort(404)
    others = db.query(
        "SELECT * FROM projects WHERE published = 1 AND id != ? "
        "ORDER BY id DESC LIMIT 3",
        (project["id"],),
    )
    return render_template(
        "public/project_detail.html", project=project, others=others
    )


@bp.route("/contact")
def contact():
    return render_template("public/contact.html")


def _render_quote(form=None, errors=None):
    return render_template(
        "public/quote.html",
        services=_published_services(),
        form=form or {},
        errors=errors or {},
    )


@bp.route("/devis", methods=["GET", "POST"])
def quote():
    if request.method == "GET":
        return _render_quote()

    if rate_limited("devis", 6, 600):
        flash(
            "Trop de demandes envoyées depuis cette connexion. "
            "Patientez quelques minutes ou appelez-nous directement.",
            "error",
        )
        return _render_quote(dict(request.form)), 429

    titles = _service_titles()
    data, errors = validate_quote(request.form, titles)
    if errors:
        return _render_quote(data, errors), 200

    reference = _insert_with_reference("quote_requests", "DEV", data)
    notify_new_quote(data, reference)
    db.log_activity("demande_devis", "quote_request", reference, data["full_name"])
    return redirect(url_for("public.quote_thanks", ref=reference))


@bp.route("/devis/merci")
def quote_thanks():
    reference = request.args.get("ref", "")
    if not REFERENCE_RE.match(reference) or not reference.startswith("DEV-"):
        reference = ""
    return render_template("public/quote_thanks.html", reference=reference)


def _render_visit(form=None, errors=None):
    return render_template(
        "public/visit.html", form=form or {}, errors=errors or {}
    )


@bp.route("/visite", methods=["GET", "POST"])
def visit():
    if request.method == "GET":
        return _render_visit()

    if rate_limited("visite", 6, 600):
        flash(
            "Trop de demandes envoyées depuis cette connexion. "
            "Patientez quelques minutes ou appelez-nous directement.",
            "error",
        )
        return _render_visit(dict(request.form)), 429

    data, errors = validate_visit(request.form)
    if errors:
        return _render_visit(data, errors), 200

    reference = _insert_with_reference("visit_requests", "VIS", data)
    notify_new_visit(data, reference)
    db.log_activity("demande_visite", "visit_request", reference, data["full_name"])
    return redirect(url_for("public.visit_thanks", ref=reference))


@bp.route("/visite/merci")
def visit_thanks():
    reference = request.args.get("ref", "")
    if not REFERENCE_RE.match(reference) or not reference.startswith("VIS-"):
        reference = ""
    return render_template("public/visit_thanks.html", reference=reference)


@bp.route("/mentions-legales")
def legal():
    return render_template("public/legal.html")


@bp.route("/confidentialite")
def privacy():
    return render_template("public/privacy.html")


@bp.route("/media/<path:filename>")
def media(filename: str):
    return send_from_directory(current_app.config["UPLOAD_FOLDER"], filename)


@bp.route("/sitemap.xml")
def sitemap():
    base = current_app.config.get("SITE_URL") or request.url_root.rstrip("/")
    entries = [
        {"loc": f"{base}{url_for('public.home')}", "priority": "1.0"},
        {"loc": f"{base}{url_for('public.about')}", "priority": "0.7"},
        {"loc": f"{base}{url_for('public.services')}", "priority": "0.9"},
        {"loc": f"{base}{url_for('public.projects')}", "priority": "0.9"},
        {"loc": f"{base}{url_for('public.contact')}", "priority": "0.8"},
        {"loc": f"{base}{url_for('public.quote')}", "priority": "0.8"},
        {"loc": f"{base}{url_for('public.visit')}", "priority": "0.6"},
        {"loc": f"{base}{url_for('public.legal')}", "priority": "0.2"},
        {"loc": f"{base}{url_for('public.privacy')}", "priority": "0.2"},
    ]
    for service in _published_services():
        entries.append(
            {
                "loc": f"{base}{url_for('public.service_detail', slug=service['slug'])}",
                "priority": "0.8",
            }
        )
    for project in db.query("SELECT slug FROM projects WHERE published = 1"):
        entries.append(
            {
                "loc": f"{base}{url_for('public.project_detail', slug=project['slug'])}",
                "priority": "0.6",
            }
        )
    xml = render_template("public/sitemap.xml", entries=entries)
    return Response(xml, mimetype="application/xml")


@bp.route("/robots.txt")
def robots():
    base = current_app.config.get("SITE_URL") or request.url_root.rstrip("/")
    content = (
        "User-agent: *\n"
        "Disallow: /admin\n"
        "Disallow: /devis/merci\n"
        "Disallow: /visite/merci\n"
        "Disallow: /media/\n"
        "\n"
        f"Sitemap: {base}/sitemap.xml\n"
    )
    return Response(content, mimetype="text/plain")


@bp.route("/sw.js")
def service_worker():
    response = send_from_directory(
        current_app.static_folder, "js/sw.js", mimetype="application/javascript"
    )
    response.headers["Service-Worker-Allowed"] = "/"
    response.headers["Cache-Control"] = "no-cache"
    return response


@bp.route("/hors-ligne")
def offline():
    return render_template("public/offline.html")


@bp.route("/sante")
def health():
    try:
        db.query_one("SELECT 1")
        database_ok = True
    except sqlite3.Error:
        database_ok = False
    status = 200 if database_ok else 503
    return (
        jsonify(
            {
                "status": "ok" if database_ok else "degraded",
                "database": database_ok,
            }
        ),
        status,
    )
