import os
import tempfile

import pytest

from app import create_app
from app import security


@pytest.fixture()
def app(tmp_path):
    security._ATTEMPTS.clear()
    application = create_app(
        {
            "TESTING": True,
            "SECRET_KEY": "test-secret",
            "DATABASE": str(tmp_path / "test.sqlite3"),
            "UPLOAD_FOLDER": str(tmp_path / "uploads"),
            "ADMIN_PASSWORD": "test-pass-123",
            "SEED_ADMIN_EMAIL": "admin@btp-ongono.cm",
            "SHOW_DEMO_BANNER": True,
            "CSRF_ENABLED": False,
        }
    )
    yield application
    security._ATTEMPTS.clear()


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def admin_client(client):
    response = client.post(
        "/admin/login",
        data={"email": "admin@btp-ongono.cm", "password": "test-pass-123"},
    )
    assert response.status_code == 302
    return client


VALID_QUOTE = {
    "full_name": "Jean Test",
    "phone": "+237 6 90 11 22 33",
    "email": "jean@example.com",
    "city": "Yaoundé",
    "project_location": "Bastos",
    "service": "Gros œuvre",
    "description": "Construction d'une maison R+1 sur un terrain de 500 m2.",
    "budget": "1 000 000 – 5 000 000 FCFA",
    "desired_start": "2027-02-01",
    "extra": "Plans disponibles.",
    "consent": "on",
}

VALID_VISIT = {
    "full_name": "Aline Test",
    "phone": "690112233",
    "email": "",
    "site_address": "Quartier Mvog-Ada, Yaoundé",
    "preferred_date": "2027-01-15",
    "time_slot": "Matin (8h–12h)",
    "purpose": "Visite du terrain et relevé de mesures.",
    "consent": "on",
}
