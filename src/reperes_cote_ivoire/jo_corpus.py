"""Connecteur Côte d'Ivoire pour le moteur générique `socle.corpus` — corpus de textes gratuits.

Le Journal officiel ivoirien n'est pas en libre accès (SGG : un fascicule public, le reste aux
abonnés ; cf. `docs/notes/corpus-jo-sgg.md`). Le corpus ivoirien est donc fait de TEXTES
officiels gratuits (lois, ordonnances, décrets, annexes fiscales, circulaires, notes DGI) repérés
à la main sur les sites des institutions ivoiriennes et listés dans `sources/textes-officiels.yml`.

Pas de requête réseau ici : le connecteur se contente de lire ce manifeste. Contrat du moteur :
`candidats(manifeste, annee) -> [(numero:int, url_pdf:str)]`, branché dans `corpus.yml` par
`connecteur: "reperes_cote_ivoire.jo_corpus:candidats"`. Le numéro est le rang du texte dans son
année, dans l'ordre du manifeste : on n'insère donc jamais un texte au milieu d'une année déjà
sondée (le cache `corpus_cache.db` est indexé par (année, numéro)) — on ajoute en fin de fichier.
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parents[2]
MANIFESTE_TEXTES = RACINE / "sources" / "textes-officiels.yml"

_ANNEE = re.compile(r"(\d{4})")


def annee_du_texte(texte: dict) -> int:
    """Année de rangement : champ `annee`, sinon la première année lue dans `date`."""
    if texte.get("annee") is not None:
        return int(texte["annee"])
    m = _ANNEE.search(str(texte.get("date", "")))
    if not m:
        raise ValueError(f"texte {texte.get('id')!r} : ni `annee` ni année dans `date`")
    return int(m.group(1))


def charger_textes(chemin: Path | None = None) -> list[dict]:
    """Liste des textes du manifeste, contrôlée (id unique, url_pdf présente)."""
    data = yaml.safe_load(Path(chemin or MANIFESTE_TEXTES).read_text(encoding="utf-8")) or {}
    textes = data.get("textes", [])
    vus: set[str] = set()
    for t in textes:
        if not t.get("id") or not t.get("url_pdf"):
            raise ValueError(f"texte sans id ou sans url_pdf : {t!r}")
        if t["id"] in vus:
            raise ValueError(f"id en double : {t['id']}")
        vus.add(t["id"])
    return textes


def textes_par_annee(chemin: Path | None = None) -> dict[int, list[dict]]:
    """{annee: [texte, ...]} dans l'ordre du manifeste."""
    par_annee: dict[int, list[dict]] = {}
    for t in charger_textes(chemin):
        par_annee.setdefault(annee_du_texte(t), []).append(t)
    return par_annee


def candidats(manifeste, annee: int) -> list[tuple[int, str]]:
    """Textes (numero, url_pdf) d'une année, pour `socle.corpus.sonder`."""
    return [(i, t["url_pdf"]) for i, t in enumerate(textes_par_annee().get(annee, []), 1)]


def texte_de(annee: int, numero: int) -> dict | None:
    """Fiche du texte rangé (annee, numero), pour relier une clé du corpus à sa référence."""
    liste = textes_par_annee().get(annee, [])
    return liste[numero - 1] if 0 < numero <= len(liste) else None
