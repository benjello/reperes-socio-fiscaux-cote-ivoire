"""Constantes pays — Côte d'Ivoire.

Le code EDEN BCEAO de la Côte d'Ivoire est « C » (les huit pays de l'UEMOA sont codés A..H dans
EDEN ; à vérifier avant tout usage, cf. socle_uemoa.connecteurs.eden). Aucun modèle OpenFisca ivoirien
n'est disponible comme dépôt voisin pour l'instant (cf. docs/notes/backlog-ci.md).
"""

from __future__ import annotations

# Code pays EDEN (BCEAO). À confirmer contre la base avant extraction.
CODE_EDEN = "C"

# Monnaie
DEVISE = "FCFA"  # franc CFA (XOF)

# Nom du package du modèle OpenFisca pays, s'il venait à exister.
MODELE_OPENFISCA = "openfisca_cote_divoire"
