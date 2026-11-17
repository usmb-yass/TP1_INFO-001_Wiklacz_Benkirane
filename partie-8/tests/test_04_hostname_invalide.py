"""Test 04 — un nom d'hôte absent du SAN est refusé."""

import requests

from config import ROOT_CA_PATH, SERVER_IP_URL
from tests.report import report


def test_04_hostname_invalide():
    objectif = (
        "Joindre le serveur par son adresse IP alors que le certificat ne contient que des noms DNS."
    )
    attendu = "requests.exceptions.SSLError (hostname / IP address mismatch)."

    error = None
    response = None
    try:
        response = requests.get(f"{SERVER_IP_URL}/", verify=ROOT_CA_PATH, timeout=10)
    except requests.exceptions.SSLError as exc:
        error = exc

    if error is not None:
        obtenu = f"SSLError levée : {error}"
    else:
        obtenu = f"HTTP {response.status_code} : l'IP a été acceptée, le contrôle du nom a échoué."

    report(objectif, attendu, obtenu)
    assert error is not None, "L'IP ne figure pas dans le SAN : la requête devait échouer."
    assert "mismatch" in str(error).lower(), (
        f"Erreur TLS inattendue (on attend un mismatch de nom) : {error}"
    )
