"""Test 05 — le second nom du SAN est accepté."""

import requests

from config import EXPECTED_BODY_WEB1, ROOT_CA_PATH, SERVER_ALT_HOSTNAME, SERVER_ALT_URL
from tests.report import report


def test_05_san_alternatif():
    objectif = (
        f"Joindre le serveur via {SERVER_ALT_HOSTNAME}, présent dans le SAN du certificat."
    )
    attendu = f"HTTP 200 et un corps contenant « {EXPECTED_BODY_WEB1} »."

    response = requests.get(f"{SERVER_ALT_URL}/", verify=ROOT_CA_PATH, timeout=10)

    report(
        objectif,
        attendu,
        f"HTTP {response.status_code}, corps = {response.text[:120]!r}",
    )
    assert response.status_code == 200
    assert EXPECTED_BODY_WEB1 in response.text
