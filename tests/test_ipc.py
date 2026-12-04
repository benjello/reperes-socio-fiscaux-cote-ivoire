"""L'IPC en cache (IHPC base 2014, BCEAO/DBnomics) déflate bien une figure en escalier."""

import csv
from pathlib import Path

import socle.frise as frise

RACINE = Path(__file__).resolve().parent.parent


def test_ipc_escalier_constants():
    rows = list(csv.DictReader((RACINE / "data" / "seriescache" / "ci-ipc.csv").open()))
    assert len(rows) >= 50  # 1971-2024
    indice = {int(r["periode"]): float(r["valeur"]) for r in rows}
    assert indice[2014] == 100.0  # année de base de l'IHPC harmonisé UEMOA
    serie = {"x": [("2010-01-01", 100.0), ("2020-01-01", 150.0)]}
    lignes, base = frise.constants_escalier(serie, ["x"], indice=indice)
    assert base == max(indice)
    assert len(lignes) > 0
