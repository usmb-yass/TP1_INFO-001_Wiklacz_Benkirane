"""Test 03 — une mauvaise CA de confiance est refusée."""

import requests

from config import SERVER_URL, WRONG_CA_PATH
from tests.report import report


def test_03_mauvaise_ca():
    objectif = (
        "Faire confiance à une autre racine que celle qui a signé le certificat du serveur."
    )
    attendu = "requests.exceptions.SSLError : la chaîne ne remonte pas à cette racine."

    error = None
    response = None
    try:
        response = requests.get(f"{SERVER_URL}/", verify=WRONG_CA_PATH, timeout=10)
    except requests.exceptions.SSLError as exc:
        error = exc

    if error is not None:
        obtenu = f"SSLError levée : {error}"
    else:
        obtenu = f"HTTP {response.status_code} : aucun SSLError, la mauvaise CA a été acceptée."

    report(objectif, attendu, obtenu)
    assert error is not None, "La requête aurait dû échouer avec une CA sans rapport."
