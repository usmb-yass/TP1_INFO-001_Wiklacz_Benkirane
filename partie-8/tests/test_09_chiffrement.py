"""Test 09 — le trafic HTTPS est chiffré sur le réseau."""

import os
import shutil
import signal
import socket
import ssl
import subprocess
import time
from pathlib import Path

import pytest
import requests

from config import (
    EXPECTED_BODY_WEB1,
    NETWORK_INTERFACE,
    ROOT_CA_PATH,
    SERVER_HOSTNAME,
    SERVER_PORT,
    SERVER_URL,
)
from tests.report import report

CAPTURE = Path(__file__).resolve().parent.parent / "capture.pcap"


def _tls_version_and_cipher():
    """Ouvre une connexion TLS validée et retourne la version et le cipher négociés."""
    context = ssl.create_default_context(cafile=ROOT_CA_PATH)
    with socket.create_connection((SERVER_HOSTNAME, SERVER_PORT), timeout=10) as sock:
        with context.wrap_socket(sock, server_hostname=SERVER_HOSTNAME) as tls:
            return tls.version(), tls.cipher()[0]


def _tcpdump_command():
    if shutil.which("tcpdump") is None:
        return None

    command = [
        "tcpdump",
        "-i",
        NETWORK_INTERFACE,
        "-w",
        str(CAPTURE),
        "-U",
        "port",
        str(SERVER_PORT),
    ]

    # Sans root, on tente sudo en mode non interactif : soit ça marche, soit on skip.
    if os.geteuid() != 0:
        if shutil.which("sudo") is None:
            return None
        command = ["sudo", "-n"] + command

    return command


def _start_capture():
    command = _tcpdump_command()
    if command is None:
        pytest.skip(
            "tcpdump/sudo indisponible : lancez la capture manuellement (voir README)."
        )

    try:
        CAPTURE.unlink()
    except (FileNotFoundError, PermissionError):
        # Un ancien fichier root peut rester : tcpdump -w le tronquera de toute façon.
        pass

    process = subprocess.Popen(
        command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
    )

    # Attendre que tcpdump ait créé le fichier de capture.
    for _ in range(25):
        if process.poll() is not None:
            _, stderr = process.communicate()
            pytest.skip(
                "tcpdump n'a pas pu démarrer (droits root ?) : " + stderr.strip()
            )
        if CAPTURE.exists():
            return process
        time.sleep(0.2)

    process.send_signal(signal.SIGINT)
    process.communicate()
    pytest.skip("tcpdump n'a pas créé de fichier de capture.")


def _stop_capture(process):
    process.send_signal(signal.SIGINT)
    try:
        process.communicate(timeout=10)
    except subprocess.TimeoutExpired:
        process.kill()
        process.communicate()


def test_09_chiffrement():
    objectif = (
        "Vérifier la version TLS négociée et l'absence de contenu HTTP en clair dans une capture."
    )
    attendu = "TLS 1.2 ou TLS 1.3 ; aucun corps HTTP lisible ; ClientHello/ServerHello visibles."

    version, cipher = _tls_version_and_cipher()
    report(
        objectif,
        attendu,
        f"version négociée = {version}, cipher = {cipher}",
    )
    assert version in ("TLSv1.2", "TLSv1.3"), f"Version TLS inattendue : {version}"

    # Capture réseau autour d'une requête HTTPS réelle.
    process = _start_capture()
    try:
        time.sleep(0.5)
        response = requests.get(f"{SERVER_URL}/", verify=ROOT_CA_PATH, timeout=10)
    finally:
        _stop_capture(process)

    assert response.status_code == 200
    assert EXPECTED_BODY_WEB1 in response.text

    raw = CAPTURE.read_bytes()
    assert len(raw) > 24, "La capture est vide."

    # Recherche naïve de texte HTTP dans les octets de la capture.
    tokens = (b"web1", b"GET / HTTP", b"HTTP/1.1 200")
    leaked = [token.decode() for token in tokens if token in raw]

    if shutil.which("tshark"):
        http = subprocess.run(
            ["tshark", "-r", str(CAPTURE), "-Y", "http"],
            capture_output=True,
            text=True,
        )
        handshakes = subprocess.run(
            [
                "tshark",
                "-r",
                str(CAPTURE),
                "-Y",
                "tls.handshake.type == 1 || tls.handshake.type == 2",
            ],
            capture_output=True,
            text=True,
        )
        hello_ok = (
            "Client Hello" in handshakes.stdout
            and "Server Hello" in handshakes.stdout
        )

        report(
            "Analyser la capture réseau (tshark).",
            "Aucun paquet HTTP et ClientHello/ServerHello présents.",
            (
                f"contenu en clair = {leaked or 'aucun'}, "
                f"paquets HTTP = {len(http.stdout.splitlines())}, "
                f"ClientHello/ServerHello = {hello_ok}"
            ),
        )

        assert not leaked, f"Du contenu HTTP en clair a fuité : {leaked}"
        assert http.stdout.strip() == "", "tshark a détecté du HTTP en clair."
        assert hello_ok, "ClientHello et ServerHello n'ont pas été retrouvés."
    else:
        report(
            "Analyser la capture réseau (contrôle binaire, tshark absent).",
            "Aucun contenu HTTP en clair.",
            f"contenu en clair = {leaked or 'aucun'}",
        )
        assert not leaked, f"Du contenu HTTP en clair a fuité : {leaked}"
