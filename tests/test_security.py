import re

from app import create_app
from app import security


def _csrf_from(html: bytes) -> str:
    match = re.search(rb'name="_csrf" value="([^"]+)"', html)
    assert match, "Jeton CSRF absent du formulaire"
    return match.group(1).decode()


def test_csrf_rejects_post_without_token(tmp_path, monkeypatch):
    security._ATTEMPTS.clear()
    app = create_app(
        {
            "TESTING": True,
            "SECRET_KEY": "test-csrf",
            "DATABASE": str(tmp_path / "csrf.sqlite3"),
            "UPLOAD_FOLDER": str(tmp_path / "uploads"),
            "ADMIN_PASSWORD": "test-pass-123",
            "CSRF_ENABLED": True,
        }
    )
    client = app.test_client()
    response = client.post(
        "/admin/login",
        data={"email": "admin@btp-ongono.cm", "password": "test-pass-123"},
    )
    assert response.status_code == 400


def test_csrf_accepts_matching_token(tmp_path):
    security._ATTEMPTS.clear()
    app = create_app(
        {
            "TESTING": True,
            "SECRET_KEY": "test-csrf-ok",
            "DATABASE": str(tmp_path / "csrf-ok.sqlite3"),
            "UPLOAD_FOLDER": str(tmp_path / "uploads"),
            "ADMIN_PASSWORD": "test-pass-123",
            "CSRF_ENABLED": True,
        }
    )
    client = app.test_client()
    page = client.get("/admin/login")
    token = _csrf_from(page.data)
    response = client.post(
        "/admin/login",
        data={
            "_csrf": token,
            "email": "admin@btp-ongono.cm",
            "password": "test-pass-123",
        },
    )
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/admin/")


def test_honeypot_rejects_bot_submission(app, client):
    from tests.conftest import VALID_QUOTE
    from app import db

    data = dict(VALID_QUOTE)
    data["website"] = "https://spam.example"
    response = client.post("/devis", data=data)
    assert response.status_code == 200
    assert "vérifiée".encode() in response.data
    with app.app_context():
        assert db.query_one("SELECT COUNT(*) AS c FROM quote_requests")["c"] == 0
