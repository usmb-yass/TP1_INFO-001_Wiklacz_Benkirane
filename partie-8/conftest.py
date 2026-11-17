"""Rend la racine du projet importable quand pytest est lancé depuis client-tls/."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
