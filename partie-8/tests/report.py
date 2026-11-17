"""Affichage homogène de l'objectif, de l'attendu et de l'obtenu de chaque test."""


def report(objectif: str, attendu: str, obtenu: str) -> None:
    print("\n" + "-" * 78)
    print(f"OBJECTIF : {objectif}")
    print(f"ATTENDU  : {attendu}")
    print(f"OBTENU   : {obtenu}")
    print("-" * 78)
