"""Test 06 — contenu du certificat présenté par le serveur."""

import ssl
from datetime import datetime, timezone
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.backends import default_backend
from cryptography.x509.oid import NameOID

from config import (
    EXPECTED_ISSUER_CN,
    EXPECTED_ROOT_CN,
    INTERMEDIATE_CA_PATH,
    ROOT_CA_PATH,
    SERVER_ALT_HOSTNAME,
    SERVER_HOSTNAME,
    SERVER_PORT,
)
from tests.report import report


def _utc(value: datetime) -> datetime:
    return value if value.tzinfo is not None else value.replace(tzinfo=timezone.utc)


def _common_name(name: x509.Name) -> str:
    return name.get_attributes_for_oid(NameOID.COMMON_NAME)[0].value


def _load_pem(path: str) -> x509.Certificate:
    return x509.load_pem_x509_certificate(Path(path).read_bytes(), default_backend())


def test_06_contenu_certificat():
    objectif = (
        "Lire le certificat envoyé par le serveur et contrôler sa validité, son émetteur et ses SAN."
    )
    attendu = (
        f"date courante dans la période de validité, issuer CN = {EXPECTED_ISSUER_CN}, "
        f"SAN contenant {SERVER_HOSTNAME} et {SERVER_ALT_HOSTNAME}."
    )

    # Le certificat est récupéré sans validation, puis analysé localement.
    pem = ssl.get_server_certificate((SERVER_HOSTNAME, SERVER_PORT))
    cert = x509.load_pem_x509_certificate(pem.encode(), default_backend())

    # Compatibilité cryptography < 42 (dates naïves) et >= 42 (dates UTC).
    if hasattr(cert, "not_valid_before_utc"):
        not_before = cert.not_valid_before_utc
        not_after = cert.not_valid_after_utc
    else:
        not_before = _utc(cert.not_valid_before)
        not_after = _utc(cert.not_valid_after)

    now = datetime.now(timezone.utc)
    issuer_cn = _common_name(cert.issuer)
    san = cert.extensions.get_extension_for_class(x509.SubjectAlternativeName).value
    dns_names = set(san.get_values_for_type(x509.DNSName))

    root_cn = _common_name(_load_pem(ROOT_CA_PATH).subject)
    intermediate_cn = _common_name(_load_pem(INTERMEDIATE_CA_PATH).subject)

    report(
        objectif,
        attendu,
        (
            f"validité = {not_before:%Y-%m-%d} → {not_after:%Y-%m-%d} "
            f"(maintenant = {now:%Y-%m-%d}), issuer CN = {issuer_cn}, "
            f"SAN = {sorted(dns_names)}, root CN = {root_cn}, "
            f"intermediate CN = {intermediate_cn}"
        ),
    )

    assert not_before <= now <= not_after, "Le certificat n'est pas valide à la date actuelle."
    assert issuer_cn == EXPECTED_ISSUER_CN, f"Émetteur inattendu : {issuer_cn}"
    assert {SERVER_HOSTNAME, SERVER_ALT_HOSTNAME} <= dns_names, (
        f"Les deux noms attendus ne sont pas dans le SAN : {sorted(dns_names)}"
    )
    assert root_cn == EXPECTED_ROOT_CN, f"Racine inattendue : {root_cn}"
    assert intermediate_cn == EXPECTED_ISSUER_CN, (
        f"Le certificat intermédiaire n'a pas le CN attendu : {intermediate_cn}"
    )
