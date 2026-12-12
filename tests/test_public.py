from app import db
from tests.conftest import VALID_QUOTE, VALID_VISIT


def test_public_pages_render(client):
    for path in [
        "/",
        "/a-propos",
        "/services",
        "/services/gros-oeuvre",
        "/realisations",
        "/realisations/exemple-immeuble-residentiel",
        "/contact",
        "/devis",
        "/visite",
        "/mentions-legales",
        "/confidentialite",
        "/hors-ligne",
    ]:
        response = client.get(path)
        assert response.status_code == 200, path
        assert b"<html" in response.data


def test_unknown_page_returns_404(client):
    assert client.get("/page-inexistante").status_code == 404


def test_quote_request_is_stored_with_reference(app, client):
    response = client.post("/devis", data=VALID_QUOTE)
    assert response.status_code == 302
    assert "/devis/merci?ref=DEV-" in response.headers["Location"]

    with app.app_context():
        row = db.query_one("SELECT * FROM quote_requests ORDER BY id DESC LIMIT 1")
        assert row is not None
        assert row["reference"].startswith("DEV-")
        assert row["status"] == "nouveau"
        assert row["full_name"] == "Jean Test"


def test_invalid_quote_is_rejected_without_storage(app, client):
    data = dict(VALID_QUOTE)
    data["phone"] = "12"
    data.pop("consent")
    response = client.post("/devis", data=data)
    assert response.status_code == 200
    assert "corrigés".encode() in response.data
    with app.app_context():
        assert db.query_one("SELECT COUNT(*) AS c FROM quote_requests")["c"] == 0


def test_visit_request_is_pending(app, client):
    response = client.post("/visite", data=VALID_VISIT)
    assert response.status_code == 302
    with app.app_context():
        row = db.query_one("SELECT * FROM visit_requests ORDER BY id DESC LIMIT 1")
        assert row["status"] == "en_attente"
        assert row["reference"].startswith("VIS-")


def test_sitemap_and_robots(client):
    sitemap = client.get("/sitemap.xml")
    assert sitemap.status_code == 200
    assert b"/services/gros-oeuvre" in sitemap.data
    robots = client.get("/robots.txt")
    assert b"Disallow: /admin" in robots.data
    assert b"Sitemap:" in robots.data


def test_health_endpoint(client):
    response = client.get("/sante")
    assert response.status_code == 200
    assert response.get_json()["database"] is True


def test_security_headers(client):
    response = client.get("/")
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert "Referrer-Policy" in response.headers
