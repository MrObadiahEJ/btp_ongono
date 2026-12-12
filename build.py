#!/usr/bin/env python3
"""Build script: rend les templates Flask en fichiers HTML statiques pour GitHub Pages."""
from __future__ import annotations

import os
import re
from datetime import datetime
from pathlib import Path

from app import create_app


# ---------------------------------------------------------------------------
# Helper: rend un template dans un contexte de requête test
# ---------------------------------------------------------------------------
def render_template_with_context(template_name: str, **context: dict) -> str:
    """Rend un template Jinja2 en HTML en utilisant le contexte courant."""
    from flask import render_template as _render_template
    # Fournir des valeurs par défaut pour les variables manquantes selon le template
    # Les templates 'quote.html' et 'visit.html' attendent `errors` et `form`
    # On fournit des dicts vides pour éviter lesUndefinedError
    default_context = {
        "errors": {},
        "form": {},
    }
    default_context.update(context)
    return _render_template(template_name, **default_context)


# ---------------------------------------------------------------------------
# Helper: remplace les URLs relatives par des URLs absolues avec le base_url
# ---------------------------------------------------------------------------
def fix_static_urls(html: str, base_url: str) -> str:
    """Ajoute le base_url aux URLs de assets statiques (/static/, /img/, /js/, /css/, etc."""
    if not base_url or base_url == "/":
        return html
    # Remplacer "/static/" par le base_url
    html = html.replace('"/static/', '"' + base_url + "static/")
    html = html.replace("'/static/',", "'" + base_url + "static/',")
    html = html.replace('src="/static/', 'src="' + base_url + 'static/')
    html = html.replace('href="/static/', 'href="' + base_url + 'static/')
    # Remplacer les chemins d'images dans img/
    html = html.replace('"/img/', '"' + base_url + 'img/')
    html = html.replace("'/img/',", "'" + base_url + "img/',")
    html = html.replace('src="/img/', 'src="' + base_url + 'img/')
    html = html.replace('href="/img/', 'href="' + base_url + 'img/')
    # Remplacer les favicons et icônes
    html = html.replace('"/static/icons/', '"' + base_url + 'static/icons/')
    html = html.replace("'/static/icons/',", "'" + base_url + 'static/icons/,')
    html = html.replace('src="/static/icons/', 'src="' + base_url + 'static/icons/')
    html = html.replace('href="/static/icons/', 'href="' + base_url + 'static/icons/')
    # Garder le manifest et le service worker
    html = html.replace('content="/static/', 'content="' + base_url + 'static/')
    html = html.replace('href="/manifest.webmanifest', 'href="' + base_url + 'manifest.webmanifest')
    html = html.replace('href="/js/sw.js', 'href="' + base_url + 'js/sw.js')
    # Remplacer les occurrences avec re.sub pour plus de flexibilité
    html = re.sub(r'content="[^"]*static/', 'content="' + base_url + 'static/', html)
    html = re.sub(r'href="[^"]*manifest\.webmanifest', 'href="' + base_url + 'manifest.webmanifest', html)
    html = re.sub(r'href="[^"]*js/sw\.js', 'href="' + base_url + 'js/sw.js', html)
    return html


# ---------------------------------------------------------------------------
# Helper: écrit un fichier en créant les dossiers parents le cas échéant
# ---------------------------------------------------------------------------
def write_html(output_path: Path, html: str, base_url: str = "") -> None:
    """Écrit du HTML en fichier, en créant les dossiers parents si nécessaire."""
    # Corriger les URLs d'assets statiques
    html = fix_static_urls(html, base_url)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")


# ---------------------------------------------------------------------------
# Main build function
# ---------------------------------------------------------------------------
def build(static_dir: str | Path = Path("docs"), base_url: str | None = None) -> None:
    static_path = Path(static_dir)
    static_path.mkdir(parents=True, exist_ok=True)

    # Créer l'app Flask et le contexte
    app = create_app()
    with app.app_context():
        # S'assurer que la base est initialisée
        from app.db import ensure_initialized, get_db, query
        ensure_initialized()

        # Charger les paramètres du site
        from app.db import get_settings
        settings = get_settings()

        # URL de base du site (pour les assets statiques)
        if base_url is None:
            base_url = app.config.get("SITE_URL") or os.environ.get("BASE_URL") or "https://mrobadiahej.github.io/btp_ongono"
        # S'assure que l'URL se termine par un slash si ce n'est pas la racine
        if base_url and base_url != "/" and not base_url.endswith("/"):
            base_url += "/"

        # Requêtes courantes via la fonction query du module db
        services = query("SELECT * FROM services WHERE published = 1 ORDER BY sort_order, id")
        projects = query("SELECT * FROM projects WHERE published = 1 ORDER BY id DESC")
        last3 = query("SELECT * FROM projects WHERE published = 1 ORDER BY id DESC LIMIT 3")
        last3_demo = any(p["is_demo"] for p in last3)

        service_categories = sorted({row["category"] for row in services})
        project_categories = sorted({row["category"] for row in projects})

        # Contexte global de template
        site_ctx = {
            "site": {
                **settings,
                "site_name": app.config.get("SITE_NAME", "Cameroun BTP Ongono"),
                "show_demo_banner": app.config.get("SHOW_DEMO_BANNER", True),
                "site_url": base_url,
            },
            "current_user": None,
            "current_year": datetime.now().year,
            "show_demo_banner": app.config.get("SHOW_DEMO_BANNER", True),
            "QUOTE_STATUSES": {
                "nouveau": "Nouveau",
                "en_cours": "En cours",
                "traite": "Traité",
                "clos": "Clos",
            },
            "VISIT_STATUSES": {
                "en_attente": "En attente",
                "confirmee": "Confirmée",
                "refusee": "Refusée",
                "a_reprogrammer": "À reprogrammer",
            },
            "PROJECT_STATUSES": {
                "termine": "Terminé",
                "en_cours": "En cours",
            },
            "TIME_SLOTS": [
                "Matin (8h–12h)",
                "Après-midi (12h–17h)",
                "Journée entière",
                "À convenir",
            ],
            "BUDGETS": [
                "À définir",
                "Moins de 1 000 000 FCFA",
                "1 000 000 – 5 000 000 FCFA",
                "5 000 000 – 20 000 000 FCFA",
                "Plus de 20 000 000 FCFA",
            ],
            "ROLES": {
                "admin": "Administrateur",
                "gestionnaire": "Gestionnaire contenu / commercial",
            },
            "SERVICE_CATEGORIES": [
                "Gros œuvre",
                "Second œuvre",
                "Travaux publics et VRD",
                "Rénovation et finitions",
                "Études, plans et devis",
            ],
            "PROJECT_CATEGORIES": [
                "Bâtiment",
                "Travaux publics",
                "Rénovation",
                "Études",
            ],
        }

        from flask import render_template

        # --- Accueil ---
        print("→ Construction de l'accueil...")
        with app.test_request_context():
            html = render_template(
                "public/home.html",
                services=services,
                projects=last3,
                demo_projects=last3_demo,
                **site_ctx,
            )
        write_html(static_path / "index.html", html, base_url)

        # --- À propos ---
        print("→ Construction de la page À propos...")
        with app.test_request_context():
            html = render_template("public/about.html", **site_ctx)
        write_html(static_path / "a-propos.html", html, base_url)

        # --- Services ---
        print("→ Construction de la page Services...")
        with app.test_request_context():
            html = render_template(
                "public/services.html",
                services=services,
                categories=service_categories,
                **site_ctx,
            )
        write_html(static_path / "services.html", html, base_url)

        # --- Détails de service ---
        for service in services:
            slug = service["slug"]
            print(f"→ Construction du service {slug}...")
            with app.test_request_context():
                html = render_template(
                    "public/service_detail.html",
                    service=service,
                    **site_ctx,
                )
            write_html(static_path / f"service-{slug}.html", html, base_url)

        # --- Portfolio / réalisations ---
        print("→ Construction de la page Portfolio...")
        with app.test_request_context():
            html = render_template(
                "public/projects.html",
                projects=projects,
                categories=project_categories,
                **site_ctx,
            )
        write_html(static_path / "realisations.html", html, base_url)

        # --- Détails de projet ---
        for project in projects:
            slug = project["slug"]
            print(f"→ Construction du projet {slug}...")
            with app.test_request_context():
                html = render_template(
                    "public/project_detail.html",
                    project=project,
                    **site_ctx,
                )
            write_html(static_path / f"realisation-{slug}.html", html, base_url)

        # --- Contact ---
        print("→ Construction de la page Contact...")
        with app.test_request_context():
            html = render_template("public/contact.html", **site_ctx)
        write_html(static_path / "contact.html", html, base_url)

        # --- Devis (page formulaire) ---
        print("→ Construction de la page Devis...")
        with app.test_request_context():
            html = render_template_with_context(
                "public/quote.html",
                services=services,
                **site_ctx,
            )
        write_html(static_path / "devis.html", html, base_url)

        # --- Devis / merci ---
        print("→ Construction de la page Devis / merci...")
        with app.test_request_context():
            html = render_template("public/quote_thanks.html", **site_ctx)
        write_html(static_path / "devis" / "merci.html", html, base_url)

        # --- Visite (page formulaire) ---
        print("→ Construction de la page Visite...")
        with app.test_request_context():
            html = render_template_with_context(
                "public/visit.html",
                **site_ctx,
            )
        write_html(static_path / "visite.html", html, base_url)

        # --- Visite / merci ---
        print("→ Construction de la page Visite / merci...")
        with app.test_request_context():
            html = render_template("public/visit_thanks.html", **site_ctx)
        write_html(static_path / "visite" / "merci.html", html, base_url)

        # --- Mentions légales ---
        print("→ Construction de la page Mentions légales...")
        with app.test_request_context():
            html = render_template("public/legal.html", **site_ctx)
        write_html(static_path / "mentions-legales.html", html, base_url)

        # --- Confidentialité ---
        print("→ Construction de la page Confidentialité...")
        with app.test_request_context():
            html = render_template("public/privacy.html", **site_ctx)
        write_html(static_path / "confidentialite.html", html, base_url)

        # --- Sitemap.xml ---
        print("→ Génération du sitemap.xml...")
        sitemap_entries = [
            {"loc": f"{base_url}", "priority": "1.0"},
            {"loc": f"{base_url}a-propos", "priority": "0.7"},
            {"loc": f"{base_url}services", "priority": "0.9"},
            {"loc": f"{base_url}realisations", "priority": "0.9"},
            {"loc": f"{base_url}contact", "priority": "0.8"},
            {"loc": f"{base_url}devis", "priority": "0.8"},
            {"loc": f"{base_url}visite", "priority": "0.6"},
            {"loc": f"{base_url}mentions-legales", "priority": "0.2"},
            {"loc": f"{base_url}confidentialite", "priority": "0.2"},
        ]
        for service in services:
            sitemap_entries.append(
                {"loc": f"{base_url}service-{service['slug']}", "priority": "0.8"}
            )
        for project in projects:
            sitemap_entries.append(
                {"loc": f"{base_url}realisation-{project['slug']}", "priority": "0.6"}
            )
        sitemap_xml = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            "<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n"
        )
        for entry in sitemap_entries:
            sitemap_xml += (
                f"  <url>\n"
                f"    <loc>{entry['loc']}</loc>\n"
                f"    <priority>{entry['priority']}</priority>\n"
                f"  </url>\n"
            )
        sitemap_xml += "</urlset>"
        write_html(static_path / "sitemap.xml", sitemap_xml, base_url="")

        # --- robots.txt ---
        print("→ Génération du robots.txt...")
        robots_content = (
            "User-agent: *\n"
            "Disallow: /admin\n"
            "Disallow: /devis/merci\n"
            "Disallow: /visite/merci\n"
            "Disallow: /media/\n"
            f"\nSitemap: {base_url.rstrip('/')}/sitemap.xml\n"
        )
        write_html(static_path / "robots.txt", robots_content, base_url="")

        # --- Copie des actifs statiques ---
        print("→ Copie des actifs statiques...")
        from shutil import copytree, rmtree as shutil_rmtree

        src_static = Path("app/static")
        if src_static.exists():
            app_static_dst = static_path / "static"
            if app_static_dst.exists():
                shutil_rmtree(app_static_dst)
            copytree(src_static, app_static_dst, dirs_exist_ok=True)

            # Icônes
            src_icons = src_static / "icons"
            if src_icons.exists():
                icons_dst = app_static_dst / "icons"
                if icons_dst.exists():
                    shutil_rmtree(icons_dst)
                copytree(src_icons, icons_dst)

            # Manifest
            manifest_src = src_static / "manifest.webmanifest"
            if manifest_src.exists():
                (app_static_dst / "manifest.webmanifest").write_text(
                    manifest_src.read_text(encoding="utf-8"), encoding="utf-8"
                )

            # Service worker
            sw_src = src_static / "js" / "sw.js"
            if sw_src.exists():
                (app_static_dst / "js").mkdir(parents=True, exist_ok=True)
                (app_static_dst / "js/sw.js").write_text(
                    sw_src.read_text(encoding="utf-8"), encoding="utf-8"
                )

            # CSS principal
            css_src = src_static / "css" / "style.css"
            if css_src.exists():
                (app_static_dst / "css").mkdir(parents=True, exist_ok=True)
                (app_static_dst / "css/style.css").write_text(
                    css_src.read_text(encoding="utf-8"), encoding="utf-8"
                )

            # JS principal
            js_src = src_static / "js" / "app.js"
            if js_src.exists():
                (app_static_dst / "js").mkdir(parents=True, exist_ok=True)
                (app_static_dst / "js/app.js").write_text(
                    js_src.read_text(encoding="utf-8"), encoding="utf-8"
                )

    print("\n✅ Construction terminée ! Les fichiers sont dans /" + str(static_path.resolve()))


if __name__ == "__main__":
    build()