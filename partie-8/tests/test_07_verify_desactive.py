"""Test 07 — sans vérification, la requête passe malgré tout."""

import warnings

import requests
from urllib3.exceptions import InsecureRequestWarning

from config import EXPECTED_BODY_WEB1, SERVER_URL
from tests.report import report


def test_07_verify_desactive():
    objectif = (
        "Montrer que verify=False désactive la vérification : la requête réussit sans CA de confiance."
    )
    attendu = "HTTP 200 et un avertissement InsecureRequestWarning."

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        response = requests.get(f"{SERVER_URL}/", verify=False, timeout=10)

    insecure_warning = any(
        issubclass(item.category, InsecureRequestWarning) for item in caught
    )

    report(
        objectif,
        attendu,
        (
            f"HTTP {response.status_code}, "
            f"InsecureRequestWarning = {'oui' if insecure_warning else 'non'}, "
            f"corps = {response.text[:80]!r}"
        ),
    )

    assert response.status_code == 200
    assert EXPECTED_BODY_WEB1 in response.text
    assert insecure_warning, "L'avertissement InsecureRequestWarning n'a pas été émis."
