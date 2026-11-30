# Backlog — repères socio-fiscaux Côte d'Ivoire

État au démarrage du dépôt (preuve que le socle sert un pays neuf). FR seulement.

## Fait

- Squelette du dépôt (pyproject dépendant du socle en git SSH, .gitignore, README, package pays).
- Volume Quarto scaffoldé via `socle-volume`.
- Une page : l'impôt sur le revenu des salaires (ITS), barème 2024 à six tranches.
- `dispositifs/impot-revenu.yml`, `glossaire.yml`, `references.json`, accueil, « comment constitué ».

## Lacunes / à reconstituer (sources non trouvées en ligne)

- **Barèmes antérieurs à 2024** : IS, CN et IGR sur salaires (1960-2023), avec les lois
  modificatrices successives. Non retrouvés en ligne ; à chercher dans les Journaux officiels de la
  République de Côte d'Ivoire.
- **Fiscalité coloniale (AOF)** : capitation et cédules des années 1930-1940 ; textes précis à
  reconstituer dans les JO de l'AOF et de la colonie de Côte d'Ivoire.
- **Détail du RICF** (barème de réduction pour charges de famille) et des seuils (fraction exonérée
  portée à 320 000 FCFA) : à sourcer article par article sur l'ordonnance 2023-719 et la doctrine
  DGI (les PDF n'ont pas été ouverts en entier, seulement les synthèses).
- **Revenus non salariaux** (BIC, fonciers, etc.) : hors périmètre de cette première page.

## Modèle OpenFisca

- **Aucun modèle OpenFisca Côte d'Ivoire** disponible comme dépôt voisin
  (`/home/benjello/projets/openfisca-cote-divoire` absent, aucun nom approchant). Le barème est donc
  saisi d'après les textes, pas lu via `socle.openfisca_params`. Quand un modèle existera : l'ajouter
  en dépendance locale de l'extra `site` et lire le barème via le socle (`inventaire`, `bareme`).

## À faire ensuite

- Registre des sources (`sources/registre.yml`) et catalogue de séries (`catalog.yml`) — non montés
  dans cette première preuve.
- Pages suivantes : TVA et droits de douane (TEC CEDEAO), séries macro (PIB, TOFE) via EDEN.

## Modèle openfisca-cote-d-ivoire en retard sur la loi (2026-11-30)
La page IR utilise le barème ITS 2024 (ordonnance 2023-719, 6 tranches mensuelles 0/16/21/24/28/32 %).
Le modèle `openfisca-cote-d-ivoire` porte encore l'ancien **IGR** (paramètre `impot_revenu.bareme`,
date 1950-01-01, 8 tranches 0/9/13/16,7/20/26/31/37,5 %, seuils annuels 300 000→10 106 000) : il
**ne reflète pas la réforme 2024**. À faire (modéliste) : dater/sourcer le nouveau barème ITS dans
le modèle (année de revenu 2024, ordonnance 2023-719, J.O. CI). Modèle non ajouté en dépendance ici
(obsolète + openfisca-core<35). La page reste la source à jour, d'après la loi.
