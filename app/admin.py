"""Espace d'administration protégé."""
from __future__ import annotations

import math

from flask import (
    Blueprint,
    abort,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

from . import db
from .constants import (
    PROJECT_CATEGORIES,
    PROJECT_STATUSES,
    QUOTE_STATUSES,
    ROLES,
    SERVICE_CATEGORIES,
    VISIT_STATUSES,
)
from .security import (
    clear_rate,
    current_user,
    login_required,
    rate_limited,
    role_required,
    safe_next,
)
from .utils import delete_upload, now_iso, save_image, unique_slug, slugify
from .validators import EMAIL_RE

bp = Blueprint("admin", __name__, url_prefix="/admin")

SETTINGS_FIELDS = [
    "company_name",
    "slogan",
    "phone",
    "phone_display",
    "whatsapp",
    "whatsapp_message",
    "email",
    "address",
    "hours",
    "map_url",
    "map_label",
    "notify_email",
    "about_history",
    "about_mission",
    "about_values",
    "about_team",
    "intervention_areas",
    "seo_description",
    "legal_updated",
    "facebook",
    "linkedin",
]


# ---------------------------------------------------------------------------
# Authentification
# ---------------------------------------------------------------------------
@bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user() is not None:
        return redirect(url_for("admin.dashboard"))

    if request.method == "POST":
        if rate_limited("login", 8, 900):
            flash(
                "Trop de tentatives de connexion. Réessayez dans quelques minutes.",
                "error",
            )
            return render_template("admin/login.html"), 429

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = db.query_one(
            "SELECT * FROM users WHERE email = ? AND active = 1", (email,)
        )
        if user is None or not check_password_hash(user["password_hash"], password):
            flash("Adresse e-mail ou mot de passe incorrect.", "error")
            return render_template("admin/login.html", email=email), 401

        session.clear()
        session["user_id"] = user["id"]
        session.permanent = True
        db.execute(
            "UPDATE users SET last_login = ? WHERE id = ?", (now_iso(), user["id"])
        )
        clear_rate("login")
        flash(f"Bienvenue, {user['name']}.", "success")
        return redirect(
            safe_next(request.form.get("next") or request.args.get("next"))
            or url_for("admin.dashboard")
        )

    return render_template("admin/login.html")


@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    flash("Vous êtes déconnecté.", "success")
    return redirect(url_for("admin.login"))


# ---------------------------------------------------------------------------
# Tableau de bord
# ---------------------------------------------------------------------------
@bp.route("/")
@login_required
def dashboard():
    counts = {
        "new_quotes": db.query_one(
            "SELECT COUNT(*) AS c FROM quote_requests WHERE status = 'nouveau'"
        )["c"],
        "open_quotes": db.query_one(
            "SELECT COUNT(*) AS c FROM quote_requests WHERE status IN ('nouveau','en_cours')"
        )["c"],
        "pending_visits": db.query_one(
            "SELECT COUNT(*) AS c FROM visit_requests WHERE status = 'en_attente'"
        )["c"],
        "published_services": db.query_one(
            "SELECT COUNT(*) AS c FROM services WHERE published = 1"
        )["c"],
        "published_projects": db.query_one(
            "SELECT COUNT(*) AS c FROM projects WHERE published = 1"
        )["c"],
    }
    recent_quotes = db.query(
        "SELECT * FROM quote_requests ORDER BY created_at DESC, id DESC LIMIT 5"
    )
    recent_visits = db.query(
        "SELECT * FROM visit_requests ORDER BY created_at DESC, id DESC LIMIT 5"
    )
    recent_activity = db.query(
        "SELECT a.*, u.name AS user_name FROM activity_log a "
        "LEFT JOIN users u ON u.id = a.user_id "
        "ORDER BY a.id DESC LIMIT 8"
    )
    return render_template(
        "admin/dashboard.html",
        counts=counts,
        recent_quotes=recent_quotes,
        recent_visits=recent_visits,
        recent_activity=recent_activity,
    )


# ---------------------------------------------------------------------------
# Services
# ---------------------------------------------------------------------------
def _parse_service_form(existing=None):
    data = {
        "title": request.form.get("title", "").strip()[:150],
        "category": request.form.get("category", "").strip(),
        "short_description": request.form.get("short_description", "").strip()[:400],
        "long_description": request.form.get("long_description", "").strip()[:6000],
        "features": request.form.get("features", "").strip()[:3000],
        "image_url": request.form.get("image_url", "").strip()[:500],
        "slug": request.form.get("slug", "").strip()[:90],
        "sort_order": request.form.get("sort_order", type=int) or 0,
        "published": 1 if request.form.get("published") == "on" else 0,
        "image": existing["image"] if existing else "",
    }
    errors: dict[str, str] = {}
    if len(data["title"]) < 2:
        errors["title"] = "Le titre est obligatoire."
    if data["category"] not in SERVICE_CATEGORIES:
        errors["category"] = "Choisissez une catégorie valide."
    if len(data["short_description"]) < 10:
        errors["short_description"] = "Ajoutez une description courte (10 caractères minimum)."
    if not 0 <= data["sort_order"] <= 999:
        errors["sort_order"] = "L'ordre doit être compris entre 0 et 999."

    slug_source = data["slug"] or data["title"]
    candidate = slugify(slug_source)
    exclude_id = existing["id"] if existing else None
    if db.query_one(
        "SELECT id FROM services WHERE slug = ? AND id IS NOT ?",
        (candidate, exclude_id),
    ):
        errors["slug"] = "Ce slug est déjà utilisé par un autre service."
    data["slug"] = candidate

    if data["image_url"] and not data["image_url"].startswith(("/static/", "/media/", "http")):
        errors["image_url"] = "L'image doit être un chemin /static/…, /media/… ou une URL http(s)."

    return data, errors


def _save_service_image(data, existing):
    file = request.files.get("image_file")
    old_image = existing["image"] if existing else ""
    if file and file.filename:
        try:
            data["image"] = save_image(file)
        except ValueError as exc:
            return str(exc), None
    elif data["image_url"]:
        data["image"] = data["image_url"]
    return None, old_image


@bp.route("/services")
@login_required
def services_list():
    services = db.query("SELECT * FROM services ORDER BY sort_order, id")
    return render_template("admin/services_list.html", services=services)


@bp.route("/services/nouveau", methods=["GET", "POST"])
@login_required
def service_new():
    if request.method == "POST":
        data, errors = _parse_service_form()
        image_error, _ = _save_service_image(data, None)
        if image_error:
            errors["image_file"] = image_error
        if errors:
            return render_template(
                "admin/service_form.html", form=data, errors=errors, service=None
            ), 200
        db.execute(
            "INSERT INTO services(slug, title, category, short_description, "
            "long_description, features, image, published, sort_order) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                data["slug"], data["title"], data["category"],
                data["short_description"], data["long_description"],
                data["features"], data["image"], data["published"],
                data["sort_order"],
            ),
        )
        db.log_activity("creation_service", "service", data["slug"], data["title"])
        flash("Service créé.", "success")
        return redirect(url_for("admin.services_list"))
    return render_template(
        "admin/service_form.html", form={"published": 1}, errors={}, service=None
    )


@bp.route("/services/<int:service_id>/modifier", methods=["GET", "POST"])
@login_required
def service_edit(service_id: int):
    service = db.query_one("SELECT * FROM services WHERE id = ?", (service_id,))
    if service is None:
        abort(404)
    if request.method == "POST":
        data, errors = _parse_service_form(service)
        image_error, old_image = _save_service_image(data, service)
        if image_error:
            errors["image_file"] = image_error
        if errors:
            return render_template(
                "admin/service_form.html", form=data, errors=errors, service=service
            ), 200
        db.execute(
            "UPDATE services SET slug = ?, title = ?, category = ?, "
            "short_description = ?, long_description = ?, features = ?, image = ?, "
            "published = ?, sort_order = ?, updated_at = ? WHERE id = ?",
            (
                data["slug"], data["title"], data["category"],
                data["short_description"], data["long_description"],
                data["features"], data["image"], data["published"],
                data["sort_order"], now_iso(), service_id,
            ),
        )
        if data["image"] != old_image:
            delete_upload(old_image)
        db.log_activity("modification_service", "service", service_id, data["title"])
        flash("Service mis à jour.", "success")
        return redirect(url_for("admin.services_list"))
    return render_template(
        "admin/service_form.html", form=dict(service), errors={}, service=service
    )


@bp.route("/services/<int:service_id>/supprimer", methods=["POST"])
@login_required
def service_delete(service_id: int):
    service = db.query_one("SELECT * FROM services WHERE id = ?", (service_id,))
    if service is None:
        abort(404)
    db.execute("DELETE FROM services WHERE id = ?", (service_id,))
    delete_upload(service["image"])
    db.log_activity("suppression_service", "service", service_id, service["title"])
    flash("Service supprimé.", "success")
    return redirect(url_for("admin.services_list"))


@bp.route("/services/<int:service_id>/publier", methods=["POST"])
@login_required
def service_toggle(service_id: int):
    service = db.query_one("SELECT * FROM services WHERE id = ?", (service_id,))
    if service is None:
        abort(404)
    new_state = 0 if service["published"] else 1
    db.execute(
        "UPDATE services SET published = ?, updated_at = ? WHERE id = ?",
        (new_state, now_iso(), service_id),
    )
    db.log_activity("publication_service", "service", service_id, str(new_state))
    flash("Statut de publication mis à jour.", "success")
    return redirect(url_for("admin.services_list"))


# ---------------------------------------------------------------------------
# Réalisations
# ---------------------------------------------------------------------------
def _parse_project_form(existing=None):
    data = {
        "title": request.form.get("title", "").strip()[:150],
        "category": request.form.get("category", "").strip(),
        "location": request.form.get("location", "").strip()[:150],
        "period": request.form.get("period", "").strip()[:80],
        "status": request.form.get("status", "termine").strip(),
        "description": request.form.get("description", "").strip()[:5000],
        "image_url": request.form.get("image_url", "").strip()[:500],
        "slug": request.form.get("slug", "").strip()[:90],
        "is_demo": 1 if request.form.get("is_demo") == "on" else 0,
        "published": 1 if request.form.get("published") == "on" else 0,
        "image": existing["image"] if existing else "",
    }
    errors: dict[str, str] = {}
    if len(data["title"]) < 2:
        errors["title"] = "Le titre est obligatoire."
    if data["category"] not in PROJECT_CATEGORIES:
        errors["category"] = "Choisissez une catégorie valide."
    if data["status"] not in PROJECT_STATUSES:
        errors["status"] = "Choisissez un état valide."
    if len(data["description"]) < 10:
        errors["description"] = "Ajoutez une description (10 caractères minimum)."

    slug_source = data["slug"] or data["title"]
    candidate = slugify(slug_source)
    exclude_id = existing["id"] if existing else None
    if db.query_one(
        "SELECT id FROM projects WHERE slug = ? AND id IS NOT ?",
        (candidate, exclude_id),
    ):
        errors["slug"] = "Ce slug est déjà utilisé par une autre réalisation."
    data["slug"] = candidate

    if data["image_url"] and not data["image_url"].startswith(("/static/", "/media/", "http")):
        errors["image_url"] = "L'image doit être un chemin /static/…, /media/… ou une URL http(s)."

    return data, errors


def _save_project_image(data, existing):
    file = request.files.get("image_file")
    old_image = existing["image"] if existing else ""
    if file and file.filename:
        try:
            data["image"] = save_image(file)
        except ValueError as exc:
            return str(exc), None
    elif data["image_url"]:
        data["image"] = data["image_url"]
    return None, old_image


@bp.route("/realisations")
@login_required
def projects_list():
    projects = db.query("SELECT * FROM projects ORDER BY id DESC")
    return render_template("admin/projects_list.html", projects=projects)


@bp.route("/realisations/nouvelle", methods=["GET", "POST"])
@login_required
def project_new():
    if request.method == "POST":
        data, errors = _parse_project_form()
        image_error, _ = _save_project_image(data, None)
        if image_error:
            errors["image_file"] = image_error
        if errors:
            return render_template(
                "admin/project_form.html", form=data, errors=errors, project=None
            ), 200
        db.execute(
            "INSERT INTO projects(slug, title, category, location, period, status, "
            "description, image, is_demo, published) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                data["slug"], data["title"], data["category"], data["location"],
                data["period"], data["status"], data["description"], data["image"],
                data["is_demo"], data["published"],
            ),
        )
        db.log_activity("creation_realisation", "project", data["slug"], data["title"])
        flash("Réalisation créée.", "success")
        return redirect(url_for("admin.projects_list"))
    return render_template(
        "admin/project_form.html",
        form={"status": "termine", "published": 1, "is_demo": 0},
        errors={},
        project=None,
    )


@bp.route("/realisations/<int:project_id>/modifier", methods=["GET", "POST"])
@login_required
def project_edit(project_id: int):
    project = db.query_one("SELECT * FROM projects WHERE id = ?", (project_id,))
    if project is None:
        abort(404)
    if request.method == "POST":
        data, errors = _parse_project_form(project)
        image_error, old_image = _save_project_image(data, project)
        if image_error:
            errors["image_file"] = image_error
        if errors:
            return render_template(
                "admin/project_form.html", form=data, errors=errors, project=project
            ), 200
        db.execute(
            "UPDATE projects SET slug = ?, title = ?, category = ?, location = ?, "
            "period = ?, status = ?, description = ?, image = ?, is_demo = ?, "
            "published = ?, updated_at = ? WHERE id = ?",
            (
                data["slug"], data["title"], data["category"], data["location"],
                data["period"], data["status"], data["description"], data["image"],
                data["is_demo"], data["published"], now_iso(), project_id,
            ),
        )
        if data["image"] != old_image:
            delete_upload(old_image)
        db.log_activity("modification_realisation", "project", project_id, data["title"])
        flash("Réalisation mise à jour.", "success")
        return redirect(url_for("admin.projects_list"))
    return render_template(
        "admin/project_form.html", form=dict(project), errors={}, project=project
    )


@bp.route("/realisations/<int:project_id>/supprimer", methods=["POST"])
@login_required
def project_delete(project_id: int):
    project = db.query_one("SELECT * FROM projects WHERE id = ?", (project_id,))
    if project is None:
        abort(404)
    db.execute("DELETE FROM projects WHERE id = ?", (project_id,))
    delete_upload(project["image"])
    db.log_activity("suppression_realisation", "project", project_id, project["title"])
    flash("Réalisation supprimée.", "success")
    return redirect(url_for("admin.projects_list"))


@bp.route("/realisations/<int:project_id>/publier", methods=["POST"])
@login_required
def project_toggle(project_id: int):
    project = db.query_one("SELECT * FROM projects WHERE id = ?", (project_id,))
    if project is None:
        abort(404)
    new_state = 0 if project["published"] else 1
    db.execute(
        "UPDATE projects SET published = ?, updated_at = ? WHERE id = ?",
        (new_state, now_iso(), project_id),
    )
    db.log_activity("publication_realisation", "project", project_id, str(new_state))
    flash("Statut de publication mis à jour.", "success")
    return redirect(url_for("admin.projects_list"))


# ---------------------------------------------------------------------------
# Demandes de devis
# ---------------------------------------------------------------------------
def _pagination(page: int, total: int, per_page: int) -> tuple[int, int]:
    pages = max(1, math.ceil(total / per_page))
    page = min(max(1, page), pages)
    return page, pages


@bp.route("/demandes")
@login_required
def quotes_list():
    q = request.args.get("q", "").strip()
    status = request.args.get("statut", "").strip()
    service = request.args.get("service", "").strip()
    page = request.args.get("page", type=int) or 1
    per_page = current_app.config["ADMIN_PAGE_SIZE"]

    where = ["1 = 1"]
    args: list = []
    if q:
        where.append(
            "(reference LIKE ? OR full_name LIKE ? OR phone LIKE ? OR city LIKE ? OR email LIKE ?)"
        )
        args.extend([f"%{q}%"] * 5)
    if status in QUOTE_STATUSES:
        where.append("status = ?")
        args.append(status)
    if service:
        where.append("service = ?")
        args.append(service)
    clause = " AND ".join(where)
    total = db.query_one(
        f"SELECT COUNT(*) AS c FROM quote_requests WHERE {clause}", tuple(args)
    )["c"]
    page, pages = _pagination(page, total, per_page)
    rows = db.query(
        f"SELECT * FROM quote_requests WHERE {clause} "
        "ORDER BY created_at DESC, id DESC LIMIT ? OFFSET ?",
        tuple(args + [per_page, (page - 1) * per_page]),
    )
    services = [
        row["service"]
        for row in db.query(
            "SELECT DISTINCT service FROM quote_requests WHERE service != '' ORDER BY service"
        )
    ]
    return render_template(
        "admin/quotes_list.html",
        quotes=rows,
        total=total,
        page=page,
        pages=pages,
        q=q,
        status=status,
        service=service,
        services=services,
    )


@bp.route("/demandes/<int:quote_id>", methods=["GET", "POST"])
@login_required
def quote_detail(quote_id: int):
    quote = db.query_one("SELECT * FROM quote_requests WHERE id = ?", (quote_id,))
    if quote is None:
        abort(404)
    if request.method == "POST":
        status = request.form.get("status", "").strip()
        note = request.form.get("internal_note", "").strip()[:2000]
        if status not in QUOTE_STATUSES:
            flash("Statut invalide.", "error")
        else:
            db.execute(
                "UPDATE quote_requests SET status = ?, internal_note = ?, "
                "updated_at = ? WHERE id = ?",
                (status, note, now_iso(), quote_id),
            )
            db.log_activity(
                "traitement_devis", "quote_request", quote["reference"], status
            )
            flash("Demande mise à jour.", "success")
            return redirect(url_for("admin.quote_detail", quote_id=quote_id))
    return render_template("admin/quote_detail.html", quote=quote)


# ---------------------------------------------------------------------------
# Demandes de visite
# ---------------------------------------------------------------------------
@bp.route("/visites")
@login_required
def visits_list():
    q = request.args.get("q", "").strip()
    status = request.args.get("statut", "").strip()
    page = request.args.get("page", type=int) or 1
    per_page = current_app.config["ADMIN_PAGE_SIZE"]

    where = ["1 = 1"]
    args: list = []
    if q:
        where.append(
            "(reference LIKE ? OR full_name LIKE ? OR phone LIKE ? OR site_address LIKE ?)"
        )
        args.extend([f"%{q}%"] * 4)
    if status in VISIT_STATUSES:
        where.append("status = ?")
        args.append(status)
    clause = " AND ".join(where)
    total = db.query_one(
        f"SELECT COUNT(*) AS c FROM visit_requests WHERE {clause}", tuple(args)
    )["c"]
    page, pages = _pagination(page, total, per_page)
    rows = db.query(
        f"SELECT * FROM visit_requests WHERE {clause} "
        "ORDER BY created_at DESC, id DESC LIMIT ? OFFSET ?",
        tuple(args + [per_page, (page - 1) * per_page]),
    )
    return render_template(
        "admin/visits_list.html",
        visits=rows,
        total=total,
        page=page,
        pages=pages,
        q=q,
        status=status,
    )


@bp.route("/visites/<int:visit_id>", methods=["GET", "POST"])
@login_required
def visit_detail(visit_id: int):
    visit = db.query_one("SELECT * FROM visit_requests WHERE id = ?", (visit_id,))
    if visit is None:
        abort(404)
    if request.method == "POST":
        status = request.form.get("status", "").strip()
        note = request.form.get("internal_note", "").strip()[:2000]
        if status not in VISIT_STATUSES:
            flash("Statut invalide.", "error")
        else:
            db.execute(
                "UPDATE visit_requests SET status = ?, internal_note = ?, "
                "updated_at = ? WHERE id = ?",
                (status, note, now_iso(), visit_id),
            )
            db.log_activity(
                "traitement_visite", "visit_request", visit["reference"], status
            )
            flash("Demande de visite mise à jour.", "success")
            return redirect(url_for("admin.visit_detail", visit_id=visit_id))
    return render_template("admin/visit_detail.html", visit=visit)


# ---------------------------------------------------------------------------
# Paramètres et compte
# ---------------------------------------------------------------------------
@bp.route("/parametres", methods=["GET", "POST"])
@role_required("admin")
def settings():
    values = db.get_settings()
    if request.method == "POST":
        new_values = {
            key: request.form.get(key, "").strip()[:8000] for key in SETTINGS_FIELDS
        }
        errors: dict[str, str] = {}
        if len(new_values["company_name"]) < 2:
            errors["company_name"] = "Le nom de l'entreprise est obligatoire."
        if not EMAIL_RE.match(new_values["email"]):
            errors["email"] = "L'adresse e-mail de contact n'est pas valide."
        if not EMAIL_RE.match(new_values["notify_email"]):
            errors["notify_email"] = "L'adresse de notification n'est pas valide."
        whatsapp = "".join(ch for ch in new_values["whatsapp"] if ch.isdigit())
        if len(whatsapp) < 8:
            errors["whatsapp"] = "Le numéro WhatsApp doit contenir au moins 8 chiffres."
        new_values["whatsapp"] = whatsapp
        for key in ("map_url", "facebook", "linkedin"):
            if new_values[key] and not new_values[key].startswith("http"):
                errors[key] = "Indiquez une URL complète commençant par http(s)."
        if errors:
            values.update(new_values)
            return render_template(
                "admin/settings.html", values=values, errors=errors
            ), 200
        db.save_settings(new_values)
        db.log_activity("modification_parametres", "settings", "", "paramètres du site")
        flash("Paramètres enregistrés.", "success")
        return redirect(url_for("admin.settings"))
    return render_template("admin/settings.html", values=values, errors={})


@bp.route("/mot-de-passe", methods=["GET", "POST"])
@login_required
def password():
    if request.method == "POST":
        current = request.form.get("current_password", "")
        new = request.form.get("new_password", "")
        confirm = request.form.get("confirm_password", "")
        user = db.query_one("SELECT * FROM users WHERE id = ?", (current_user()["id"],))
        errors: dict[str, str] = {}
        if user is None or not check_password_hash(user["password_hash"], current):
            errors["current_password"] = "Le mot de passe actuel est incorrect."
        if len(new) < 8:
            errors["new_password"] = "Le nouveau mot de passe doit contenir au moins 8 caractères."
        if new != confirm:
            errors["confirm_password"] = "La confirmation ne correspond pas."
        if errors:
            return render_template("admin/password.html", errors=errors), 200
        db.execute(
            "UPDATE users SET password_hash = ? WHERE id = ?",
            (generate_password_hash(new), current_user()["id"]),
        )
        db.log_activity("changement_mot_de_passe", "user", current_user()["id"], "")
        flash("Mot de passe modifié.", "success")
        return redirect(url_for("admin.dashboard"))
    return render_template("admin/password.html", errors={})


@bp.app_template_filter("status_class")
def status_class(value: str) -> str:
    return {
        "nouveau": "badge-blue",
        "en_cours": "badge-amber",
        "traite": "badge-green",
        "clos": "badge-gray",
        "en_attente": "badge-amber",
        "confirmee": "badge-green",
        "refusee": "badge-red",
        "a_reprogrammer": "badge-blue",
        "termine": "badge-green",
    }.get(value, "badge-gray")
