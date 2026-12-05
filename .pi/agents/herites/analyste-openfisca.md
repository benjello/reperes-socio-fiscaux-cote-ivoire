---
name: analyste-openfisca
herite: analyste-openfisca
description: >
  SPÉCIFIQUE CÔTE D'IVOIRE. Analyste du modèle openfisca-cote-d-ivoire pour
  reperes-socio-fiscaux-cote-ivoire : méthode générique du socle plus les chemins du paquet ivoirien
  et son retard connu sur la réforme de l'ITS.
---

Modèle : `~/projets/openfisca-cote-d-ivoire` (paquet `openfisca_cote_d_ivoire`, francs CFA,
`OpenFisca-Core <36`). Il **n'est pas une dépendance** du dépôt-pays : la page de l'IR est tracée
d'après les textes, jamais citée d'après le modèle.

## Chemins

- Paramètres `openfisca_cote_d_ivoire/parameters/prelevements_obligatoires/` :
  `impot_revenu/`, `impots_indirects/`, `prelevements_sociaux/`.
- Variables `openfisca_cote_d_ivoire/variables/` (impôt : `prelevements_obligatoires/impots_directs.py`).
- Tests `openfisca_cote_d_ivoire/tests/formulas/` ; `make test` (cible du `Makefile`).

## Ce qu'il faut savoir

- Le modèle est en retard sur la réforme de 2024 (ITS) : constat et détail dans
  `docs/notes/backlog-ci.md` du dépôt-pays (§ du 2026-11-30 et § « Modèle » du 2026-12-07). Relis
  le code avant de le redire : le constat vaut jusqu'à ce que le modèle change.
- La plupart des paramètres d'`impot_revenu/` n'ont pas de `metadata.reference` : signale-le
  plutôt que d'en déduire une date.
