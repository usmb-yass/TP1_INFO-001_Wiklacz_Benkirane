"""Test 02 — une CA racine inconnue est refusée."""

import requests

from config import SERVER_URL
from tests.report import report


def test_02_ca_inconnue():
    objectif = (
        "Vérifier le certificat avec le magasin de confiance par défaut de requests, "
        "qui ne contient pas Root Lorne."
    )
    attendu = (
        "requests.exceptions.SSLError "
        "(« unable to get local issuer certificate »)."
    )

    error = None
    response = None
    try:
        response = requests.get(f"{SERVER_URL}/", verify=True, timeout=10)
    except requests.exceptions.SSLError as exc:
        error = exc

    if error is not None:
        obtenu = f"SSLError levée : {error}"
    else:
        obtenu = (
            f"HTTP {response.status_code} : aucun SSLError, "
            "le certificat a été accepté par le magasin de confiance par défaut."
        )

    report(objectif, attendu, obtenu)
    assert error is not None, (
        "La requête aurait dû échouer : Root Lorne ne doit pas être dans le magasin de confiance."
    )
