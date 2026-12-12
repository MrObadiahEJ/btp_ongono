from app import db
from tests.conftest import VALID_QUOTE


def test_admin_requires_login(client):
    response = client.get("/admin/", follow_redirects=False)
    assert response.status_code == 302
    assert "/admin/login" in response.headers["Location"]
    assert client.get("/admin/demandes").status_code == 302


def test_login_rejects_bad_password(client):
    response = client.post(
        "/admin/login", data={"email": "admin@btp-ongono.cm", "password": "mauvais"}
    )
    assert response.status_code == 401
    assert b"incorrect" in response.data


def test_admin_dashboard_after_login(admin_client):
    for path in [
        "/admin/",
        "/admin/demandes",
        "/admin/visites",
        "/admin/services",
        "/admin/realisations",
        "/admin/parametres",
        "/admin/mot-de-passe",
    ]:
        assert admin_client.get(path).status_code == 200, path


def test_service_creation_and_publication(app, admin_client):
    response = admin_client.post(
        "/admin/services/nouveau",
        data={
            "title": "Service test",
            "category": "Gros œuvre",
            "short_description": "Une description courte valide.",
            "long_description": "Une description longue.",
            "features": "Prestation A\nPrestation B",
            "sort_order": "8",
            "published": "on",
        },
    )
    assert response.status_code == 302
    with app.app_context():
        service = db.query_one("SELECT * FROM services WHERE title = 'Service test'")
        assert service is not None
        assert service["slug"] == "service-test"
        assert service["published"] == 1
    assert admin_client.get("/services/service-test").status_code == 200


def test_hidden_service_is_not_public(app, admin_client):
    admin_client.post(
        "/admin/services/nouveau",
        data={
            "title": "Service masqué",
            "category": "Second œuvre",
            "short_description": "Une description courte valide.",
        },
    )
    with app.app_context():
        service = db.query_one("SELECT * FROM services WHERE title = 'Service masqué'")
        assert service["published"] == 0
    assert admin_client.get("/services/service-masque").status_code == 404


def test_quote_status_update(app, admin_client):
    admin_client.post("/devis", data=VALID_QUOTE)
    with app.app_context():
        quote = db.query_one("SELECT * FROM quote_requests ORDER BY id DESC LIMIT 1")
        quote_id = quote["id"]
    response = admin_client.post(
        f"/admin/demandes/{quote_id}",
        data={"status": "traite", "internal_note": "Devis envoyé."},
    )
    assert response.status_code == 302
    with app.app_context():
        updated = db.query_one("SELECT * FROM quote_requests WHERE id = ?", (quote_id,))
        assert updated["status"] == "traite"
        assert updated["internal_note"] == "Devis envoyé."


def test_gestionnaire_cannot_open_settings(app, client):
    with app.app_context():
        from werkzeug.security import generate_password_hash

        db.execute(
            "INSERT INTO users(name, email, password_hash, role) VALUES (?, ?, ?, 'gestionnaire')",
            ("Gestion", "gestion@example.com", generate_password_hash("gestion-pass")),
        )
    client.post(
        "/admin/login",
        data={"email": "gestion@example.com", "password": "gestion-pass"},
    )
    assert client.get("/admin/").status_code == 200
    assert client.get("/admin/parametres").status_code == 403


def test_upload_rejects_invalid_image_contents(app, admin_client):
    from io import BytesIO

    response = admin_client.post(
        "/admin/services/nouveau",
        data={
            "title": "Service fichier",
            "category": "Gros œuvre",
            "short_description": "Une description courte valide.",
            "image_file": (BytesIO(b"ceci n'est pas une image"), "fake.png"),
        },
        content_type="multipart/form-data",
    )
    assert response.status_code == 200
    assert b"image valide" in response.data
    with app.app_context():
        assert db.query_one("SELECT id FROM services WHERE title = 'Service fichier'") is None


def test_upload_rejects_oversized_image(app, admin_client):
    from io import BytesIO

    oversized = b"\x89PNG\r\n\x1a\n" + b"0" * (app.config["MAX_IMAGE_SIZE"] + 1)
    response = admin_client.post(
        "/admin/services/nouveau",
        data={
            "title": "Service volumineux",
            "category": "Gros œuvre",
            "short_description": "Une description courte valide.",
            "image_file": (BytesIO(oversized), "grande.png"),
        },
        content_type="multipart/form-data",
    )
    assert response.status_code == 200
    assert b"d\xc3\xa9passe 5 Mo" in response.data
    with app.app_context():
        assert db.query_one("SELECT id FROM services WHERE title = 'Service volumineux'") is None
