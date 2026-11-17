"""Test 08 — le routage Nginx fonctionne derrière TLS."""

import requests

from config import (
    EXPECTED_BODY_WEB1,
    EXPECTED_BODY_WEB2,
    ROOT_CA_PATH,
    SERVER_URL,
)
from tests.report import report


def test_08_routes_https():
    objectif = "Vérifier que le reverse proxy sert web1 sur / et web2 sur /admin/ en HTTPS."
    attendu = f"/ → « {EXPECTED_BODY_WEB1} » et /admin/ → « {EXPECTED_BODY_WEB2} »."

    root = requests.get(f"{SERVER_URL}/", verify=ROOT_CA_PATH, timeout=10)
    admin = requests.get(f"{SERVER_URL}/admin/", verify=ROOT_CA_PATH, timeout=10)

    report(
        objectif,
        attendu,
        (
            f"/ → HTTP {root.status_code}, corps = {root.text[:80]!r} ; "
            f"/admin/ → HTTP {admin.status_code}, corps = {admin.text[:80]!r}"
        ),
    )

    assert root.status_code == 200
    assert admin.status_code == 200
    assert EXPECTED_BODY_WEB1 in root.text
    assert EXPECTED_BODY_WEB2 in admin.text
