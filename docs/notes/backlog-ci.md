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

## Vues riches du socle (enrichissement 2026-12-01)

Ajout des **vues riches** (`socle.figtools_riche.figure_tabs`, onglets Graphique / Données itables
interactives / Sources / Base législative), sans retrait de contenu factuel :

- `site/impot-revenu.qmd` : barème ITS 2024 (`fig-ir-bareme`) + callout « Base législative du barème ».
- `site/impots-indirects.qmd` : taux de TVA (`fig-tva-taux`) et cinq bandes du TEC CEDEAO (`fig-tec-bandes`).
- `site/annexe-comptes-nation.qmd` : PIB nominal base 2015 en table interactive (`fig-pib-nominal`).
- Infrastructure : socle bumpé vers `main` (contenait `figtools_riche`), `itables>=2.9.2` ajouté à
  l'extra `site` du `pyproject.toml`, `site/references.json` enveloppé en `{"items": [...]}` (format
  attendu par `figtools_riche._ref_index`, accepté par Quarto et `socle.references`).

### Frises non forcées, faute de dates sourcées (→ à reconstituer)

Le socle fournit `socle.frise` (figures en escalier de valeurs datées), mais **aucune frise n'a pu
être tracée** sans invention de date :

- **Taux normal de TVA** : la baisse de **20 % → 18 %** par la loi de finances 2003 est sourcée
  (@ciocde2016ci), mais seule la date de 2003 est datée ; la **date d'entrée du taux de 20 %** n'est
  pas sourcée. Une frise exige ≥ 2 dates d'effet sourcées → reportée. À reconstituer : texte et date
  d'instauration du taux de 20 % (directive TVA de l'UEMOA / CGI ancien, JO).
- **Barème de l'IR** : un seul état daté disponible (ITS 2024). Les barèmes antérieurs (IS, CN, IGR
  avant 2024) ne sont pas retrouvés (cf. lacunes ci-dessus) → pas de frise IGR→ITS possible pour
  l'instant. À reconstituer via les JO pour permettre une frise du taux marginal supérieur.

## À faire ensuite

- Registre des sources (`sources/registre.yml`) et catalogue de séries (`catalog.yml`) — non montés
  dans cette première preuve.
- Pages suivantes : TVA et droits de douane (TEC CEDEAO), séries macro (PIB, TOFE) via EDEN.

## Rendement par impôt : ITS et TVA à reconstituer (2026-12-01)
Le plan comptes nationaux (`plan-macro.yml`) relie désormais les dispositifs au TOFE détaillé BCEAO
EDEN (`corpus/bceao/tofe-sn-ci-ml-2018-2022.csv`, bloc CÔTE D'IVOIRE). Snapshots créés :
`data/seriescache/ci-recettes-fiscales.csv` (agrégat « Recettes fiscales ») et
`ci-commerce-exterieur.csv` (« Impôts sur le commerce extérieur » = rendement des droits de douane,
rattaché à `droits-douane`). **Non isolables** dans cette source, donc `serie_rendement` vide :
- **ITS / impôt sur les traitements et salaires** : la ligne « Impôts directs » du TOFE est **nulle**
  (0,000) sur 2018-2022. Rendement à reconstituer (annuaires DGI, lois de règlement).
- **TVA** : aucune ligne TVA n'est isolée dans ce TOFE (seul l'agrégat « Recettes fiscales »).
  Rendement à reconstituer (DGI).
Ces deux séries débloqueront `ratios_prelevements_md` et `structure_recettes_md` de `socle.plan`.

## Modèle openfisca-cote-d-ivoire en retard sur la loi (2026-11-30)
La page IR utilise le barème ITS 2024 (ordonnance 2023-719, 6 tranches mensuelles 0/16/21/24/28/32 %).
Le modèle `openfisca-cote-d-ivoire` porte encore l'ancien **IGR** (paramètre `impot_revenu.bareme`,
date 1950-01-01, 8 tranches 0/9/13/16,7/20/26/31/37,5 %, seuils annuels 300 000→10 106 000) : il
**ne reflète pas la réforme 2024**. À faire (modéliste) : dater/sourcer le nouveau barème ITS dans
le modèle (année de revenu 2024, ordonnance 2023-719, J.O. CI). Modèle non ajouté en dépendance ici
(obsolète + openfisca-core<35). La page reste la source à jour, d'après la loi.

## Corpus JO : le SGG ne le permet pas (2026-12-03)
Sondage détaillé : `docs/notes/corpus-jo-sgg.md`. `web.sgg.gouv.ci/journal-officiel` n'offre qu'un
fascicule (n° 18 du 2 mai 2002, scan, téléversé 5 fois) ; le JO complet est derrière
l'identification abonnés de `sgg.gouv.ci/jo.php`. Pas de `corpus.yml` ni de connecteur. À arbitrer
(humain) : demander un accès abonné au SGG, ou constituer au cas par cas les fascicules cités à
partir de copies ministérielles (finances.gouv.ci, famille.gouv.ci…), ce qui demanderait au moteur
`socle.corpus` un mode « liste d'URL explicites ».

## Corpus de textes gratuits et vérification des dispositifs (2026-12-03)
Détail : `docs/notes/corpus-textes-gratuits.md`. Corpus `~/projets/jo-cote-ivoire` (35 textes
officiels gratuits : DGBF, budget.gouv.ci, Trésor, DGI, Douanes, CNPS, SGG), connecteur
`reperes_cote_ivoire.jo_corpus`, manifeste `corpus.yml`. Dispositifs ITS, TVA, douane revus
(citations dans `sources/citations-jo.yml`). Reports :
- **Chapitres à corriger (qmd non touchés)** : `_impot_revenu.qmd` l. 126 — le relèvement
  300 000 → 320 000 F porte sur la fraction exonérée des pensions et rentes viagères (note DGI
  n° 00026, p. 1 et 3), pas sur « les plus bas salaires » ; `_impots_indirects.qmd` l. 154-172 —
  en 2015 le PCS est à 1 % (circ. 1687), les taux PCS 0,8 % + PUA 0,2 % sont attestés par les
  circulaires 1883 (2017) et 2258 (2023) ; remplacer @deloitte2024ci par la note DGI 00026.
  Golden à régénérer après rendu.
- **TVA 20 % → 18 % (LF 2003)** rétrogradé `annonce` : texte national introuvable en libre accès
  (JO/CNDJ abonnés ; finances.gouv.ci vide pour 2003).
- **Barèmes IS/CN/IGR 1960-2023** : toujours à reconstituer (CGI anciens non diffusés).
- Annexes fiscales 2013-2016 et 2021 introuvables en libre accès sur un site national.
- Ordonnance n° 2023-719 et ordonnance n° 2026-03 : texte intégral absent des sites nationaux.
- OCR complet à faire si un dispositif « sécurité sociale » est ouvert : loi 99-477,
  ordonnance 2019-636, CGRAE 2012 (statut `indexe_sommaire`).
- Socle (à remonter) : option `--no-verify-tls` pour la CLI ; `verifier` aveugle aux
  numéros de circulaire ; détection des couches texte non décodables à l'indexation.

## Dépouillement CNPS / CGRAE / SMIG (2026-12-03)

Fait : `dispositifs/cotisations-sociales.yml`, `dispositifs/smig.yml`, `data/smig.csv`, 14 citations
(`sources/citations-jo.yml`), note `docs/notes/depouillement-cnps-smig.md` ; 5 textes ajoutés au
corpus (2012-04, 2012-05, 2013-03, 2020-04, 2021-03), OCR complet de 5 scans.

Reports :
- Manifeste : l'entrée `decret-2013-791` (clé 2013-02) contient le décret 2013-711 (fichier SGG
  interverti) ; à requalifier ou retirer lors d'un nettoyage du cache (le vrai décret = 2013-03).
- Décret n° 2022-986 (SMIG 75 000) : réessayer `dcf.ci` (injoignable le 2026-12-03).
- JO (abonnés) : taux retraite CNPS avant 2012 et sa répartition, plafond retraite 2 700 000 FCFA
  (texte et date), décret SMIG 36 607 FCFA et SMIG antérieurs, texte officiel de l'ordonnance
  2012-03 (seule une copie ressaisie est libre), textes CGRAE d'avant 2012 (6 % / 12 %, `annonce`).
- Non traités : CMU (CNAM), SMAG, SMIG horaire, minima catégoriels.
- `docs/notes/corpus-textes-gratuits.md` compte encore 35 textes (40 désormais).

## Dépouillement prestations familiales / enregistrement / impôt foncier (2026-12-03)

Fait : `dispositifs/prestations-familiales.yml` (5 étapes), `dispositifs/droits-enregistrement.yml`
(8), `dispositifs/taxe-fonciere.yml` (5), 24 citations (`sources/citations-jo.yml`), note
`docs/notes/depouillement-pf-enregistrement-foncier.md` ; 7 textes ajoutés au corpus (2015-01,
2017-03, 2018-02, 2020-05, 2022-03, 2022-04, 2024-05 ; corpus : 47 fascicules).

Reports :
- Aucune page `site/` ni golden pour ces trois dispositifs (non demandé) ; à ouvrir si besoin.
- JO / textes non libres : décrets de montants PF avant 2015 et date d'effet des montants
  prénatales / maternité / foyer ; décret n° 2017-486 ; ordonnances 2013-280, 2014-163, 2015-206
  (dates exactes 10 → 7 → 6 → 4 %, aujourd'hui `annonce`) ; AF 2014 art. 9-11 (taux fonciers
  9 % / 3 %, date d'effet 2014 tirée des notes du CGI HTML) et AF 2016 art. 12.
- À réconcilier : seuil art. 754 (10 M selon DGI vs 0 selon CGI 2026) ; « 3 % si vendeur non BIC »
  (barème DGI 2020) ; plus-value art. 762 (15 % vs 17 % × 20 %, relire AF 2025 art. 37) ;
  AF 2026 13 % vs 0,5 % sur la valeur marchande ; numérotation art. 28/29 de l'AF 2025.
- Erreur DGI à signaler dans les pages : « Système fiscal ivoirien » 2024 p. 60 (échanges 4 % / 10 %,
  périmés depuis l'AF 2019 : 3 % / 2 %).
- Le CGI HTML (dgi.cgici.com/V2026) n'est pas archivé dans le corpus : envisager une capture datée
  des pages 40-43 et 177 si on veut le citer avec `verifier`.
- `sources/textes-officiels.yml` : l'en-tête annonce toujours « 35 textes » (47 désormais).

## Dépouillement retraites / droits d'accises (2026-12-03)

Fait : `dispositifs/retraites.yml` (7 étapes), `dispositifs/droits-accises.yml` (21), 17 citations
(`sources/citations-jo.yml`), note `docs/notes/depouillement-retraites-accises.md` ; 2 textes ajoutés
au corpus (2012-06 décret 2012-652, OCR ; 2022-05 fiche CNPS vieillesse ; corpus : 49 fascicules).

Reports :
- JO / textes non libres : arrêtés de pension minimum CNPS (30 000 F : date et texte) ; ordonnance
  2026 modifiant la loi 99-477 (réforme d'octobre 2025, aujourd'hui `annonce`) ; ordonnance 2025-407
  (prime spéciale CGRAE) ; règles CGRAE d'avant 2012 ; ordonnance 2018-145 (accises, date d'effet) ;
  annexes fiscales 2015, 2016, 2021 ; ordonnances TSU antérieures et 2014-50.
- `cgrae.ci` bloqué (HTTP 503) : vérification manuelle.
- Couche texte à encodage décalé (+29) des annexes fiscales 2017 et 2018 : la FTS n'y trouve rien ;
  à remonter au socle (détection à l'indexation, ou OCR forcé de ces deux fichiers).
- Divergences à suivre : base minimale tabac AF 2025 (40 000 F dans le PDF DGBF vs 20 000 F au CGI) ;
  brochure DGI 2025 (solidarité 2 % au lieu de 6 %) ; brochure 2024 (tarifs TSU périmés).
- Coquille de la loi 99-477 art. 150 (« minimum » pour « maximum ») à signaler dans les pages.
- Pas de `site/` ni golden pour ces deux dispositifs (non demandé) ; `docs/notes/corpus-textes-gratuits.md`
  et l'en-tête du manifeste ne comptent pas les 49 textes.
