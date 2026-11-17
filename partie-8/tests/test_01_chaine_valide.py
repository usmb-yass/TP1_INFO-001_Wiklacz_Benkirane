"""Test 01 — la chaîne de certification est valide."""

import requests

from config import EXPECTED_BODY_WEB1, ROOT_CA_PATH, SERVER_URL
from tests.report import report


def test_01_chaine_valide():
    objectif = ("Interroger le serveur en HTTPS en ne faisant confiance qu'à Root Lorne.")
    attendu = f"HTTP 200 et un corps : « {EXPECTED_BODY_WEB1} »."

    response = requests.get(f"{SERVER_URL}/", verify=ROOT_CA_PATH, timeout=10)

    report(
        objectif,
        attendu,
        f"HTTP {response.status_code}, corps = {response.text[:120]!r}",
    )
    assert response.status_code == 200
    assert EXPECTED_BODY_WEB1 in response.text
