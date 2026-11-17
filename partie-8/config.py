"""Configuration centrale du client TLS.

Toutes les valeurs viennent du fichier .env : rien n'est codé en dur ici.
Les chemins relatifs sont résolus depuis le dossier client-tls/.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


def _required(name: str) -> str:
    """Retourne une variable obligatoire ou échoue avec un message clair."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Variable {name} absente : copiez .env.example vers .env puis complétez-le."
        )
    return value


def _cert_path(name: str) -> str:
    """Résout un chemin de certificat relativement à client-tls/."""
    path = Path(_required(name)).expanduser()
    if not path.is_absolute():
        path = BASE_DIR / path
    return str(path.resolve())


# Serveur
SERVER_HOSTNAME = _required("SERVER_HOSTNAME")
SERVER_ALT_HOSTNAME = _required("SERVER_ALT_HOSTNAME")
SERVER_IP = _required("SERVER_IP")
SERVER_PORT = int(_required("SERVER_PORT"))

# Certificats de confiance
ROOT_CA_PATH = _cert_path("ROOT_CA_PATH")
INTERMEDIATE_CA_PATH = _cert_path("INTERMEDIATE_CA_PATH")
WRONG_CA_PATH = _cert_path("WRONG_CA_PATH")

# Valeurs attendues
EXPECTED_ISSUER_CN = _required("EXPECTED_ISSUER_CN")
EXPECTED_ROOT_CN = _required("EXPECTED_ROOT_CN")
EXPECTED_BODY_WEB1 = _required("EXPECTED_BODY_WEB1")
EXPECTED_BODY_WEB2 = _required("EXPECTED_BODY_WEB2")

# Réseau
NETWORK_INTERFACE = _required("NETWORK_INTERFACE")

# URL dérivées
SERVER_URL = f"https://{SERVER_HOSTNAME}:{SERVER_PORT}"
SERVER_ALT_URL = f"https://{SERVER_ALT_HOSTNAME}:{SERVER_PORT}"
SERVER_IP_URL = f"https://{SERVER_IP}:{SERVER_PORT}"
