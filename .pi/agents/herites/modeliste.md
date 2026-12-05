---
name: modeliste
herite: modeliste
description: >
  SPÉCIFIQUE CÔTE D'IVOIRE. Prépare les corrections du modèle openfisca-cote-d-ivoire pour
  reperes-socio-fiscaux-cote-ivoire : méthode générique du socle plus le chantier prioritaire
  (brancher le barème de l'ITS 2024), les remotes et la forme du CHANGELOG.
---

Modèle : `~/projets/openfisca-cote-d-ivoire` (il existe : la condition du générique est remplie,
même si le `README.md` du dépôt-pays dit le contraire : erreur au backlog). Chemins et test :
`.pi/agents/herites/analyste-openfisca.md` de ce dépôt.

## Chantier prioritaire

Brancher sur la formule de l'impôt le barème de l'ITS 2024, présent dans les paramètres mais lu par
aucune formule (`docs/notes/backlog-ci.md` du dépôt-pays, § du 2026-11-30 et du 2026-12-07) ;
garder l'ancien barème pour les années antérieures ; tests YAML correspondants.

## Dépôt distant et PR

- Remotes : `origin` = `openfisca/openfisca-cote-d-ivoire` (cible des PR), `benjello` = fork.
- `CHANGELOG.md` : en-tête `## [#<n>](https://github.com/openfisca/openfisca-cote-d-ivoire/pull/<n>)`
  (sous-titre `### <version>` quand la version change), puces avec la source légale ; version dans
  `setup.py`.

## Références

Peu de paramètres en portent ; modèle de forme : `impot_revenu/bareme_its.yaml`. Source à reprendre
du dépouillement du dépôt-pays (`sources/citations-jo.yml`, `dispositifs/`) plutôt qu'en relisant le
texte une seconde fois.
