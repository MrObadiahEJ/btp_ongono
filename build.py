#!/usr/bin/env python3
"""Build script: rend les templates Flask en fichiers HTML statiques.

Le résultat est destiné à GitHub Pages, qui sert le projet dans un sous-dossier
(https://mrobadiahej.github.io/btp_ongono/). Toutes les URL internes générées
par ``url_for`` sont donc réécrites avec le préfixe du site, et les pages sont
écrites dans une arborescence qui reprend les routes Flask :

    /                     -> index.html
    /a-propos             -> a-propos/index.html
    /services/<slug>      -> services/<slug>/index.html
    /realisations/<slug>  -> realisations/<slug>/index.html
    ...

Cela permet aux liens « propres » de fonctionner aussi bien en local qu'en
ligne, sans dépendre d'une règle de réécriture serveur.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

from app import create_app

DEFAULT_SITE_URL = "https://mrobadiahej.github.io/btp_ongono"

# Routes publiques -> chemin relatif dans docs/ (dossier terminé par /).
ROUTE_OUTPUTS = {
    "/": "",
    "/a-propos": "a-propos/",
    "/services": "services/",
    "/realisations": "realisations/",
    "/contact": "contact/",
    "/devis": "devis/",
    "/devis/merci": "devis/merci/",
    "/visite": "visite/",
    "/visite/merci": "visite/merci/",
    "/mentions-legales": "mentions-legales/",
    "/confidentialite": "confidentialite/",
    "/hors-ligne": "hors-ligne/",
    "/admin/login": "admin/",
    "/sitemap.xml": "sitemap.xml",
    "/robots.txt": "robots.txt",
    "/sw.js": "sw.js",
}

# Anciens fichiers plats générés par les premières versions du build.
STALE_TOP_LEVEL = (
    "about.html",
    "a-propos.html",
    "confidentialite.html",
    "contact.html",
    "devis.html",
    "error.html",
    "home.html",
    "legal.html",
    "mentions-legales.html",
    "offline.html",
    "privacy.html",
    "projects.html",
    "quote.html",
    "quote_thanks.html",
    "realisations.html",
    "services.html",
    "visit.html",
    "visit_thanks.html",
    "visite.html",
)

# Attributs HTML contenant une URL à réécrire.
URL_ATTR_RE = re.compile(
    r'(?P<attr>\b(?:href|src|action|poster|data-thanks)\s*=\s*)(?P<quote>["\'])(?P<url>[^"\']*)(?P=quote)',
    re.IGNORECASE,
)
CSS_URL_RE = re.compile(r"url\(\s*(?P<quote>[\"']?)(?P<url>/[^)\"']+)(?P=quote)\s*\)")


def render_template_with_context(template_name: str, **context: dict) -> str:
    """Rend un template Jinja2 avec des valeurs par défaut tolérantes."""
    from flask import render_template as _render_template

    default_context = {"errors": {}, "form": {}}
    default_context.update(context)
    return _render_template(template_name, **default_context)


def normalise_base_url(base_url: str | None) -> str:
    """Retourne une URL de base terminée par « / » (ou « / » pour la racine)."""
    if base_url is None:
        base_url = os.environ.get("BASE_URL") or os.environ.get("SITE_URL") or DEFAULT_SITE_URL
    base_url = base_url.strip()
    if not base_url or base_url == "/":
        return "/"
    return base_url.rstrip("/") + "/"


def base_path(base_url: str) -> str:
    """Chemin de base du site : « / » ou « /btp_ongono/ »."""
    if base_url == "/":
        return "/"
    path = urlsplit(base_url).path or "/"
    return path if path.endswith("/") else path + "/"


def output_for_route(path: str) -> str | None:
    """Convertit une route Flask en chemin statique relatif."""
    if path in ROUTE_OUTPUTS:
        return ROUTE_OUTPUTS[path]

    service = re.fullmatch(r"/services/([^/]+)", path)
    if service:
        return f"services/{service.group(1)}/"

    project = re.fullmatch(r"/realisations/([^/]+)", path)
    if project:
        return f"realisations/{project.group(1)}/"

    if path.startswith("/admin"):
        return "admin/"

    if path.startswith("/static/") or path.startswith("/media/"):
        return path.lstrip("/")

    return None


def rewrite_url(raw_url: str, base_url: str) -> str:
    """Réécrit une URL interne pour la racine ou un sous-dossier GitHub Pages."""
    url = raw_url.strip()
    if not url:
        return raw_url
    if url.startswith(("#", "//", "mailto:", "tel:", "data:", "javascript:")):
        return raw_url
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", url):
        return raw_url
    if not url.startswith("/"):
        return raw_url

    # Séparer le chemin du suffixe « ?query » / « #ancre ».
    path, suffix = url, ""
    for index, char in enumerate(url):
        if char in "?#":
            path, suffix = url[:index], url[index:]
            break

    target = output_for_route(path)
    if target is None:
        # Route inconnue : on la garde dans le site au lieu de la renvoyer à la
        # racine du domaine (où elle produirait une 404 sur GitHub Pages).
        target = path.lstrip("/")

    return base_url + target + suffix


def rewrite_html_urls(html: str, base_url: str) -> str:
    """Ajoute le préfixe du site à toutes les URL internes du HTML."""

    def replace_attr(match: re.Match[str]) -> str:
        new_url = rewrite_url(match.group("url"), base_url)
        return f'{match.group("attr")}{match.group("quote")}{new_url}{match.group("quote")}'

    def replace_css_url(match: re.Match[str]) -> str:
        new_url = rewrite_url(match.group("url"), base_url)
        return f'url({match.group("quote")}{new_url}{match.group("quote")})'

    html = URL_ATTR_RE.sub(replace_attr, html)
    html = CSS_URL_RE.sub(replace_css_url, html)
    return html


def write_html(output_path: Path, html: str, base_url: str = "") -> None:
    """Écrit un fichier HTML en créant les dossiers parents si nécessaire."""
    html = rewrite_html_urls(html, base_url)
    # Évite les espaces en fin de ligne laissés par l'indentation Jinja.
    html = "\n".join(line.rstrip() for line in html.splitlines()) + "\n"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")


def clean_stale_files(static_path: Path) -> None:
    """Supprime les pages plates des anciens builds (structure obsolète)."""
    for name in STALE_TOP_LEVEL:
        path = static_path / name
        if path.is_file():
            path.unlink()
    for pattern in ("service-*.html", "realisation-*.html"):
        for path in static_path.glob(pattern):
            if path.is_file():
                path.unlink()
    for name in ("devis/merci.html", "visite/merci.html"):
        path = static_path / name
        if path.is_file():
            path.unlink()
    old_public = static_path / "public"
    if old_public.exists():
        shutil.rmtree(old_public)


def write_manifest(source: Path, destination: Path, base_url: str) -> None:
    """Copie le manifeste PWA en corrigeant ses URL pour le sous-dossier."""
    data = json.loads(source.read_text(encoding="utf-8"))

    def fix(value: str) -> str:
        if isinstance(value, str) and value.startswith("/"):
            return base_url + value.lstrip("/")
        return value

    data["start_url"] = base_url
    data["scope"] = base_url
    for icon in data.get("icons", []):
        icon["src"] = fix(icon.get("src", ""))
    for shortcut in data.get("shortcuts", []):
        shortcut["url"] = fix(shortcut.get("url", ""))
        for icon in shortcut.get("icons", []):
            icon["src"] = fix(icon.get("src", ""))

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def copy_static_assets(static_path: Path, base_url: str) -> None:
    """Copie app/static vers docs/static et publie sw.js à la racine."""
    from shutil import copytree, rmtree

    source = Path("app/static")
    if not source.exists():
        return

    destination = static_path / "static"
    if destination.exists():
        rmtree(destination)
    copytree(source, destination, dirs_exist_ok=True)

    # Manifeste PWA : les URL absolues doivent inclure le sous-dossier.
    manifest_source = source / "manifest.webmanifest"
    if manifest_source.exists():
        write_manifest(manifest_source, destination / "manifest.webmanifest", base_url)

    # Service worker à la racine, comme la route Flask /sw.js.
    service_worker = source / "js" / "sw.js"
    if service_worker.exists():
        (static_path / "sw.js").write_text(
            service_worker.read_text(encoding="utf-8"), encoding="utf-8"
        )


def build(static_dir: str | Path = Path("docs"), base_url: str | None = None) -> None:
    static_path = Path(static_dir)
    static_path.mkdir(parents=True, exist_ok=True)
    base_url = normalise_base_url(base_url)
    site_root = base_path(base_url)

    app = create_app()
    with app.app_context():
        from app.db import ensure_initialized, get_settings, query

        ensure_initialized()
        settings = get_settings()

        services = query("SELECT * FROM services WHERE published = 1 ORDER BY sort_order, id")
        projects = query("SELECT * FROM projects WHERE published = 1 ORDER BY id DESC")
        last3 = query("SELECT * FROM projects WHERE published = 1 ORDER BY id DESC LIMIT 3")
        last3_demo = any(project["is_demo"] for project in last3)

        service_categories = sorted({row["category"] for row in services})
        project_categories = sorted({row["category"] for row in projects})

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
            "static_build": True,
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

        def render_page(template: str, route: str, **context) -> str:
            page_context = {**site_ctx, "errors": {}, "form": {}, **context}
            with app.test_request_context(route):
                return render_template(template, **page_context)

        def output_page(route: str) -> Path:
            relative = output_for_route(route) or ""
            if not relative:
                return static_path / "index.html"
            if relative.endswith("/"):
                return static_path / relative / "index.html"
            return static_path / relative

        # --- Page d'accueil ---
        print("→ Construction de l'accueil...")
        html = render_page(
            "public/home.html",
            "/",
            services=services,
            projects=last3,
            demo_projects=last3_demo,
        )
        write_html(output_page("/"), html, base_url)

        # --- À propos ---
        print("→ Construction de la page À propos...")
        html = render_page("public/about.html", "/a-propos")
        write_html(output_page("/a-propos"), html, base_url)

        # --- Services ---
        print("→ Construction de la page Services...")
        html = render_page(
            "public/services.html",
            "/services",
            services=services,
            categories=service_categories,
            selected="",
        )
        write_html(output_page("/services"), html, base_url)

        # --- Détails de service ---
        for service in services:
            slug = service["slug"]
            route = f"/services/{slug}"
            print(f"→ Construction du service {slug}...")
            html = render_page(
                "public/service_detail.html",
                route,
                service=service,
            )
            write_html(output_page(route), html, base_url)

        # --- Portfolio / réalisations ---
        print("→ Construction de la page Portfolio...")
        html = render_page(
            "public/projects.html",
            "/realisations",
            projects=projects,
            categories=project_categories,
            selected_category="",
            selected_status="",
            demo_projects=any(row["is_demo"] for row in projects),
        )
        write_html(output_page("/realisations"), html, base_url)

        # --- Détails de projet ---
        for project in projects:
            slug = project["slug"]
            route = f"/realisations/{slug}"
            print(f"→ Construction du projet {slug}...")
            html = render_page(
                "public/project_detail.html",
                route,
                project=project,
            )
            write_html(output_page(route), html, base_url)

        # --- Contact ---
        print("→ Construction de la page Contact...")
        html = render_page("public/contact.html", "/contact")
        write_html(output_page("/contact"), html, base_url)

        # --- Devis (page formulaire) ---
        print("→ Construction de la page Devis...")
        html = render_page(
            "public/quote.html",
            "/devis",
            services=services,
        )
        write_html(output_page("/devis"), html, base_url)

        # --- Devis / merci ---
        print("→ Construction de la page Devis / merci...")
        html = render_page("public/quote_thanks.html", "/devis/merci")
        write_html(output_page("/devis/merci"), html, base_url)

        # --- Visite (page formulaire) ---
        print("→ Construction de la page Visite...")
        html = render_page("public/visit.html", "/visite")
        write_html(output_page("/visite"), html, base_url)

        # --- Visite / merci ---
        print("→ Construction de la page Visite / merci...")
        html = render_page("public/visit_thanks.html", "/visite/merci")
        write_html(output_page("/visite/merci"), html, base_url)

        # --- Mentions légales ---
        print("→ Construction de la page Mentions légales...")
        html = render_page("public/legal.html", "/mentions-legales")
        write_html(output_page("/mentions-legales"), html, base_url)

        # --- Confidentialité ---
        print("→ Construction de la page Confidentialité...")
        html = render_page("public/privacy.html", "/confidentialite")
        write_html(output_page("/confidentialite"), html, base_url)

        # --- Page hors ligne (PWA) ---
        print("→ Construction de la page Hors ligne...")
        html = render_page("public/offline.html", "/hors-ligne")
        write_html(output_page("/hors-ligne"), html, base_url)

        # --- Espace administration (notice statique) ---
        print("→ Construction de la page Administration...")
        html = render_page(
            "public/admin_notice.html",
            "/admin/login",
            canonical_override=f"{base_url}admin/",
        )
        write_html(output_page("/admin/login"), html, base_url)

        # --- Page 404 pour GitHub Pages ---
        print("→ Construction de la page 404...")
        with app.test_request_context("/404"):
            html = render_template(
                "public/error.html",
                code=404,
                title="Page introuvable",
                message="La page demandée n'existe pas ou a été déplacée.",
                canonical_override=f"{base_url}404.html",
                **site_ctx,
            )
        write_html(static_path / "404.html", html, base_url)

        # --- Sitemap.xml ---
        print("→ Génération du sitemap.xml...")
        sitemap_entries = [
            {"loc": f"{base_url}", "priority": "1.0"},
            {"loc": f"{base_url}a-propos/", "priority": "0.7"},
            {"loc": f"{base_url}services/", "priority": "0.9"},
            {"loc": f"{base_url}realisations/", "priority": "0.9"},
            {"loc": f"{base_url}contact/", "priority": "0.8"},
            {"loc": f"{base_url}devis/", "priority": "0.8"},
            {"loc": f"{base_url}visite/", "priority": "0.6"},
            {"loc": f"{base_url}mentions-legales/", "priority": "0.2"},
            {"loc": f"{base_url}confidentialite/", "priority": "0.2"},
        ]
        for service in services:
            sitemap_entries.append(
                {"loc": f"{base_url}services/{service['slug']}/", "priority": "0.8"}
            )
        for project in projects:
            sitemap_entries.append(
                {
                    "loc": f"{base_url}realisations/{project['slug']}/",
                    "priority": "0.6",
                }
            )
        sitemap_xml = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        )
        for entry in sitemap_entries:
            sitemap_xml += (
                "  <url>\n"
                f"    <loc>{entry['loc']}</loc>\n"
                f"    <priority>{entry['priority']}</priority>\n"
                "  </url>\n"
            )
        sitemap_xml += "</urlset>"
        write_html(static_path / "sitemap.xml", sitemap_xml)

        # --- robots.txt ---
        print("→ Génération du robots.txt...")
        robots_content = (
            "User-agent: *\n"
            f"Disallow: {site_root}admin\n"
            f"Disallow: {site_root}devis/merci\n"
            f"Disallow: {site_root}visite/merci\n"
            f"Disallow: {site_root}media/\n"
            f"\nSitemap: {base_url}sitemap.xml\n"
        )
        write_html(static_path / "robots.txt", robots_content)

        # --- Nettoyage des anciens fichiers plats ---
        clean_stale_files(static_path)

        # --- Actifs statiques ---
        print("→ Copie des actifs statiques...")
        copy_static_assets(static_path, base_url)

        # --- Drapeaux GitHub Pages ---
        (static_path / ".nojekyll").write_text("", encoding="utf-8")

    print(f"\n✅ Construction terminée ! Les fichiers sont dans {static_path.resolve()}")
    print(f"   URL de base utilisée : {base_url}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Génère la version statique du site.")
    parser.add_argument(
        "--base-url",
        default=None,
        help=(
            "URL publique du site (ex. https://mrobadiahej.github.io/btp_ongono). "
            "Utiliser « / » pour une prévisualisation à la racine."
        ),
    )
    parser.add_argument(
        "--output",
        default="docs",
        help="Dossier de sortie (par défaut : docs).",
    )
    args = parser.parse_args()
    build(args.output, args.base_url)


if __name__ == "__main__":
    main()
