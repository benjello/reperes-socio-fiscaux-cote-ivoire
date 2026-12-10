# Backlog — repères socio-fiscaux Côte d'Ivoire

> **Datation.** Les dates 2026-12-06 à 2026-12-08 écrites ici sont une dérive des agents : elles désignent le 2026-12-05 (horloge système, commits). Gardées telles quelles pour l'ordre des étapes.

État au démarrage du dépôt (preuve que le socle sert un pays neuf). FR seulement.

## Fait

- Squelette du dépôt (pyproject dépendant du socle en git SSH, .gitignore, README, package pays).
- Volume Quarto scaffoldé via `socle-volume`.
- Une page : l'impôt sur le revenu des salaires (ITS), barème 2024 à six tranches.
- `dispositifs/impot-revenu.yml`, `glossaire.yml`, `references.json`, accueil, « comment constitué ».

## Lacunes / à reconstituer (sources non trouvées en ligne)

- **Barèmes antérieurs à 2024** : IS, CN et IGR sur salaires (1960-2023), avec les lois
  modificatrices successives. Non retrouvés en ligne ; à chercher dans les Journaux officiels de la
  République de Côte d'Ivoire. *(2026-12-09 : état 1997-2023 chiffré, voir la section du
  2026-12-09 en fin de fichier ; 1960-1997 reste à reconstituer.)*
- **Fiscalité coloniale (AOF)** : capitation et cédules des années 1930-1940 ; textes précis à
  reconstituer dans les JO de l'AOF et de la colonie de Côte d'Ivoire.
- **Détail du RICF** (barème de réduction pour charges de famille) et des seuils (fraction exonérée
  portée à 320 000 FCFA, qui est celle des pensions et rentes viagères : sourcée sur la note DGI
  00026 le 2026-12-03) : à sourcer article par article sur l'ordonnance 2023-719 et la doctrine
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
  d'instauration du taux de 20 % (directive TVA de l'UEMOA / CGI ancien, JO). Instruit le 2026-12-08
  (`sources-afrique-ouest/docs/notes/uemoa-droit-derive.md`) : 20 % est le plafond de la fourchette
  UEMOA (15-20 %, dès la directive 02/98), mais **antérieur** : réforme de janvier 1994, 25 → 20 %
  (Banque mondiale 13115-CI, 1994, p. 11 ; texte ivoirien non retrouvé) ; taux unique de 20 % HT par
  l'annexe fiscale de la loi n° 2001-338 du 14 juin 2001, art. 6 (JORCI n° 26 du 28 juin 2001,
  vérifié). Avec 2003 (18 %), la frise a désormais ≥ 2 dates d'effet sourcées. Détail et fichiers :
  `sources-afrique-ouest/docs/notes/uemoa-droit-derive.md` (§ TVA).
- **Accises** (`dispositifs/droits-accises.yml`, vers les l. 174 et 307) : directive 03/98/CM/UEMOA
  modifiée par 03/2009/CM/UEMOA (vérifiée) ; parfumerie et cosmétiques 5-15 %, assiette au prix
  sortie-usine hors TVA (art. 4). Tabacs : directive 01/2017/CM/UEMOA, fourchette 50-150 %
  (art. 6), transposition au 31 décembre 2019 ; abroge 03/98 pour les tabacs (vérifiée). Même note ;
  à reporter dans le dispositif.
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
- ~~**Chapitres à corriger**~~ — FAIT (voir « Remise en ordre des chapitres » ci-dessous) :
  `_impot_revenu.qmd` l. 126 — le relèvement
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
- ~~Manifeste : l'entrée `decret-2013-791` (clé 2013-02) contient le décret 2013-711 (fichier SGG
  interverti) ; à requalifier ou retirer lors d'un nettoyage du cache (le vrai décret = 2013-03).~~ — fait
  (2026-12-04 : requalifiée, voir « Finitions » en fin de fichier).
- Décret n° 2022-986 (SMIG 75 000) : réessayer `dcf.ci` (injoignable le 2026-12-03).
- JO (abonnés) : taux retraite CNPS avant 2012 et sa répartition, plafond retraite 2 700 000 FCFA
  (texte et date), décret SMIG 36 607 FCFA et SMIG antérieurs, texte officiel de l'ordonnance
  2012-03 (seule une copie ressaisie est libre), textes CGRAE d'avant 2012 (6 % / 12 %, `annonce`).
- Non traités : CMU (CNAM), SMAG, SMIG horaire, minima catégoriels.
- ~~`docs/notes/corpus-textes-gratuits.md` compte encore 35 textes~~ — fait (49, 2026-12-03).

## Dépouillement prestations familiales / enregistrement / impôt foncier (2026-12-03)

Fait : `dispositifs/prestations-familiales.yml` (5 étapes), `dispositifs/droits-enregistrement.yml`
(8), `dispositifs/taxe-fonciere.yml` (5), 24 citations (`sources/citations-jo.yml`), note
`docs/notes/depouillement-pf-enregistrement-foncier.md` ; 7 textes ajoutés au corpus (2015-01,
2017-03, 2018-02, 2020-05, 2022-03, 2022-04, 2024-05 ; corpus : 47 fascicules).

Reports :
- Aucune page `site/` ni golden pour ces trois dispositifs (non demandé) ; à ouvrir si besoin. — droits d'enregistrement : FAIT (chapitre pilote, 2026-12-04, voir plus bas).
- JO / textes non libres : décrets de montants PF avant 2015 et date d'effet des montants
  prénatales / maternité / foyer ; décret n° 2017-486 ; ordonnances 2013-280, 2014-163, 2015-206
  (dates exactes 10 → 7 → 6 → 4 %, aujourd'hui `annonce`) ; AF 2014 art. 9-11 (taux fonciers
  9 % / 3 %, date d'effet 2014 tirée des notes du CGI HTML) et AF 2016 art. 12.
- À réconcilier : seuil art. 754 (10 M selon DGI vs 0 selon CGI 2026) ; « 3 % si vendeur non BIC »
  (barème DGI 2020) ; plus-value art. 762 (15 % vs 17 % × 20 %, relire AF 2025 art. 37) ;
  AF 2026 13 % vs 0,5 % sur la valeur marchande ; numérotation art. 28/29 de l'AF 2025.
- ~~Erreur DGI à signaler dans les pages : « Système fiscal ivoirien » 2024 p. 60 (échanges 4 % / 10 %,
  périmés depuis l'AF 2019 : 3 % / 2 %)~~ — déjà signalée (NB du dispositif, rendu).
- Le CGI HTML (dgi.cgici.com/V2026) n'est pas archivé dans le corpus : envisager une capture datée
  des pages 40-43 et 177 si on veut le citer avec `verifier`.
- ~~`sources/textes-officiels.yml` : l'en-tête annonce toujours « 35 textes »~~ — fait (49).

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
- ~~Coquille de la loi 99-477 art. 150 à signaler dans les pages~~ — déjà fait : signalée (« sic »)
  dans `dispositifs/retraites.yml`, rendue dans le chapitre « salariés du secteur privé ».
- ~~Pas de `site/` ni golden~~ (chapitres ouverts depuis) ; ~~compte de 49 textes~~ — fait (cf. ci-dessous).

## Remise en ordre des chapitres et du décompte du corpus (2026-12-03)

Constat : le commit 7b939e1 avait déjà appliqué l'essentiel des corrections (pensions 320 000,
PCS 1 % en 2015, Deloitte retiré de tous les qmd) sans mettre ce backlog à jour. Complété et
revérifié sur les PDF du corpus (OCR tesseract + image) :
- `site/fr/fiscalite/_impot_revenu.qmd` : « relevé de 300 000 à 320 000 FCFA » la fraction exonérée
  des pensions et rentes viagères, note DGI 00026 avec pages (p. 1 et 3 ; abattement de 20 %
  supprimé : p. 5) ; réduction de 75 % pour les retraités de plus de 70 ans (p. 3).
- `site/fr/fiscalite/_impots_indirects.qmd` : 2015 = RST 1 %, PCC 0,5 %, PCS 1 % transitoire
  (circ. 1687, nouvelle réf. `cidouanes2014tec`) ; PCS 0,8 % + PUA 0,2 % attestés par les circ. 1883
  et 2258 (nouvelle réf. `cidouanes2023tec`) ; ajoutées à `site/fr/fiscalite/references.json`.
- `sources/citations-jo.yml` : qmd ajoutés aux `fichiers` des quatre citations ; p. 5 de la note 00026.
- Décompte : 49 textes (49 entrées du manifeste, 49 PDF, cache : 35 `indexe`, 13 `indexe_ocr`,
  1 `indexe_sommaire`) dans `sources/textes-officiels.yml`, `corpus-textes-gratuits.md`, `corpus-jo.md`.
- Erreur DGI « Système fiscal ivoirien » 2024 p. 60 : déjà signalée (NB) dans
  `dispositifs/droits-enregistrement.yml`, rendue dans le chapitre droits d'enregistrement.
- Build : `socle-structurer`, `socle-assembler --optimiser`, golden recapturé (inchangé : il ne
  suit pas le texte courant), `socle-recette` OK, `socle-deployer verifier --rendu` OK, pytest 5/5.

Reports :
- Texte (et date) qui a fait passer le PCS de 1 % à 0,8 % + PUA 0,2 % : non trouvé dans le corpus
  (la circ. 1883 dit déjà « demeurent en vigueur ») ; le chapitre le dit « à établir ».
- ~~Réf. `cidouanes2017tec` de `references.json` pointe `douanes.ci/node/40613`, la citation JO
  le PDF `base_documentaire/3786.pdf` : à harmoniser.~~ — fait (2026-12-04).
- `deloitte2024ci` reste dans `references.json` : conservé (2026-12-04), car encore référencé par
  `glossaire.yml` (entrées `its` et `ricf`, champ `references`) ; à remplacer là par une source
  primaire (note DGI 00026) avant de le retirer des quatre `references.json`.
- `socle-recette` échoue (tiers unpkg, site_libs dupliqués) si l'on assemble sans `--optimiser` :
  toujours suivre la commande du workflow.
- Le golden ne détecte pas une correction de texte courant (contenu identique après réécriture) :
  limite à noter côté socle.

## Finitions (2026-12-04)

Fait :
- `sources/citations-jo.yml` : champ `cherche` (phrase de l'objet, p. 1) sur les circulaires 1883
  (« CEDEAO basé sur la version 2017 du Système Harmonisé ») et 2258 (« … version 2022 … ») : les deux
  numéros sont illisibles à l'OCR (tampons « N° _* © 8 3 7SEPMBPE », « N° _? 2 5 8 #8PE »). `verifier`
  (socle local, `uv run --with-editable ../socle-socio-fiscal`, mode constat) : les deux `retrouve`,
  p. 1, correspondance `cherche`. Constat dans `sources/citations-jo.constat.yml` (fichier engendré,
  nouveau ; `--appliquer` non utilisé).
- `cidouanes2017tec` : URL = PDF archivé au corpus (`base_documentaire/3786.pdf`, cf. `provenance.csv`)
  dans les quatre `site/fr/*/references.json` ; `url_page` node/40613 conservée au manifeste.
- Manifeste : `decret-2013-791` → `decret-2013-711` (requalifié : titre, date 2013-10-18, champ `note`),
  même rang (clé cote_ivoire-2013-02 inchangée, aucun fichier supprimé) ; titre de
  `decret-2013-791-sgg` et note de la citation SMIG mis à jour.

Reports :
- Le dépôt doit tirer la version du socle qui gère `cherche` / `.constat.yml` (sinon `verifier` du
  socle épinglé ignore `cherche`) ; décider si `citations-jo.constat.yml` est versionné ou ignoré.
- Constat (65 citations) : 39 `retrouve`, 20 `sans_reference` (fiches CNPS, brochures DGI,
  communiqués) et 6 `absent_corpus` (ordonnance 2012-03 ×2, arrêté 2020-065, AF 2017 art. 3, AF 2018
  note, AF 2023 art. 4) :
  ajouter des `cherche` ou les textes au corpus.
- Le rendu (`references.json` modifié) n'a pas été relancé ici (build fait par un autre agent).
- `docs/notes/depouillement-cnps-smig.md` cite encore l'ancien id `decret-2013-791` (→ `decret-2013-711` ; note historique).

## Retiré des pages publiées (2026-12-04, garde-fou anti-jargon du socle)
« Ce qui manque » de `site/fr/fiscalite/_annexe_comptes_nation.qmd` → « Limites des séries » ;
renvois « portée au backlog du dépôt » retirés de `_impot_revenu.qmd` et `_impots_indirects.qmd` ;
« en cache » reformulé (`index.qmd`, `fiscalite/index.qmd`, note de lecture PIB) ; « voir
cotisations-sociales.yml » → « voir le volume Cotisations sociales » (`dispositifs/retraites.yml`).
Reports :
- désagréger l'agrégat « Recettes fiscales » par impôt (ITS, TVA, autres indirects) depuis une
  autre source (annuaires DGI/DGD, lois de règlement) → structure des recettes complète ;
- reconstituer le rendement propre de l'ITS (ligne « Impôts directs » nulle dans le TOFE EDEN
  2018-2022) et de la TVA (aucune ligne TVA isolée).

## Chapitre pilote droits d'enregistrement (2026-12-04)

Fait : fiche de plan `docs/notes/fiscalite-droits-enregistrement-plan.md` (architecte) ;
`site/fr/fiscalite/_droits_enregistrement.qmd` réécrit selon `rediger-un-chapitre.md` du socle
(~100 → ~7 150 mots de source ; cinq ruptures : 2012 crédit-bail, 2013-2015 droit de vente
10 → 4 %, 2016 droits sociaux, 2017 successions, 2024 cessions hors notaire ; blocs
`.chronologie-repliable` avec colonne « Portée ») ; 9 clés ajoutées à `site/fr/fiscalite/references.json`
(`ci2011af2012`, `ci2016af2017`, `ci2018af2019`, `ci2023af2024`, `cigouv2015ccm`,
`dgi2020baremeenregistrement`, `dgi2022doctrine`, `dgi2024systemefiscal`, `cicgi2026`) ; 4 entrées
de glossaire (`droits-enregistrement`, `droit-mutation`, `droit-fixe`, `credit-bail`) ; golden
recapturé (seul ce chapitre change). Les quatre réconciliations ouvertes (art. 754, « 3 % vendeur
non BIC », art. 762, DGI 2024 p. 60) sont dites dans le texte comme divergences de sources ; elles
restent ouvertes ci-dessous. La divergence AF 2026 13 % / 0,5 % relève de la taxe foncière (domicile
unique) : non traitée dans ce chapitre.

Reports (documentaliste) — ancres `<!-- RECHERCHE … -->` du chapitre :
- Ordonnances n° 2013-280 (24-4-2013), 2014-163 (2-4-2014), 2015-206 (24-3-2015), 2015-771 : texte,
  taux fixé par chacune, date d'effet (JO abonnés ; SGG ne les publie pas ; communiqués CCM du
  24-4-2013 et du 22-4-2015 sans taux) ; source d'époque disant l'objectif (l'objectif « Doing
  Business » n'est connu que par un communiqué non lu → non publié).
- Art. 754 : régime des capitaux < 10 M (ord. n° 2013-281 ; AF 2013 art. 14) ; « 3 % si vendeur non
  soumis aux BIC » (barème DGI 2020) : quel texte ? ; AF 2025 art. 37 (art. 762) à relire, et date de
  création du prélèvement sur plus-value (section sans tableau replié faute d'évolution).
- Mise en place : texte fondateur et régime colonial (enregistrement en AOF) ; date du droit fixe de
  18 000 F ; barème des successions d'avant 2017 ; tarif de l'art. 754 avant 2013 ; AF 2016 art. 12.
- Contexte de chaque réforme dans les sources de l'époque (CCM, FMI, presse) : rien d'écrit au-delà
  des exposés des motifs.
- Rendement : relever les lignes « 716 Droits de timbre et d'enregistrement » / « 7162 Droits
  d'enregistrement » des lois de finances au corpus (LF 2012 : 126,3 Md
  prévus contre 82,8 ; LDFI 2014 : 66,0 Md, avec une ligne 71623 café-cacao ; LF 2024 : 215,1 Md dont 7162 =
  173,1 Md) — chiffres repérés, non vérifiés ni publiés ; compléter par lois de règlement / DGI ;
  puis figure budgétaire, part du PIB base 2015.
- Population couverte : nombre d'actes enregistrés par catégorie (statistiques DGI).
- Indice des prix à la consommation pour les montants en FCFA constants : l'IHPC de la BCEAO
  (`ci-ipc`, 1971-2024) sert au barème de l'IGR année par année, 1979-2023 (2026-12-09,
  `socle.bareme_reel`, @fig-ir-igr-annuel). Restent en FCFA courants : droit fixe, abattement
  successoral. À vérifier dans `ci-ipc` : recul de 68,4 à 63,6 en 1997 et 66,5 en 1998 comme en 1999
  (la Banque mondiale donne une hausse en 1997) — comparer EDEN et l'INS avant de s'y fier.

Reports (bibliographe / dépôt) :
- `dgi2024impotstaxes` : la clé dit 2024, le document à l'URL est l'édition 2025 (Word du
  04-06-2025) et n'a pas de date → citations rendues « Direction générale des impôts, p. 70 »,
  ambiguës à côté des autres publications DGI. Décider d'une date et l'appliquer dans les quatre
  `references.json`.
- Les annexes fiscales (`type: legislation`, sans auteur) se rendent par leur titre complet dans
  l'appel de citation : lourd ; envisager un auteur institutionnel ou un titre court.
- `dispositifs/droits-enregistrement.yml` : champs `article` en « p. 75 du PDF » (règle 13 : « p. 75 »),
  repris tels quels dans la « Base législative » engendrée ; la base liste aussi la transcription
  notariale non officielle de l'ord. 2014-163. À corriger par le documentaliste.
- `uv run pytest` prend un pytest hors environnement (ModuleNotFoundError) ; la commande qui passe :
  `uv run --extra site --with-editable ../socle-socio-fiscal --with pytest python -m pytest` (5 tests).

Besoins socle (à remonter, non modifié ici) :
- `socle.dispositif` : un champ `portee` (rupture / étape de… / ajustement) par étape, et un rendu
  « registre replié » (texte, article, page, portée) qui remplace la table manuelle ; `chronologie_md`
  n'a ni colonne Portée ni classement.
- `base_legislative_md` : normaliser « p. N du PDF » → « p. N » ou le signaler en recette.
- `socle-recette` : contrôle des TODO/RECHERCHE oubliés visibles et des clés de glossaire `#g-` sans
  entrée.

## Modèle (constat du 2026-12-07, session « agents »)

- [ ] `openfisca-cote-d-ivoire` : `parameters/.../bareme_its.yaml` (ITS 2024, sourcé) existe mais
  n'est lu par aucune formule ; `variables/impots_directs.py` lit encore l'ancien barème (IGR, non
  sourcé). À brancher (agent `modeliste`). Constat par lecture du code, non testé par simulation.
- [ ] `README.md` (§ « Modèle OpenFisca ») et § « Modèle OpenFisca » ci-dessus disent qu'aucun modèle
  n'existe (cherché sous `openfisca-cote-divoire`) : il existe, `../openfisca-cote-d-ivoire`
  (`OpenFisca-Core >=34.2.6,<36.0`, cf. § du 2026-11-30). À corriger.

## Valeurs de la TVA et des droits de douane saisies dans les dispositifs (2026-12-05, `socle.repere`)

- Fait : `parametres:` dans `dispositifs/tva.yml` et `droits-douane.yml` ; `_impots_indirects.qmd`
  lit les taux par `repere.en_vigueur` (plus de constantes en dur) et rend l'historique replié par
  `repere.section_md(valeurs=False)` ; socle verrouillé à `d33f84c`, golden format 2 recapturé.
  Détail : `socle-socio-fiscal/docs/notes/plan-helper-section-dispositif.md` § Étape 3.
- `chemin` déclaré, instantané non capturé : la capture (`socle-instantanes --depuis-dispositifs`)
  se fait dans l'environnement du modèle ; elle permettrait `repere.ecarts` (loi ≠ modèle).
- Prélèvements communautaires saisis au seul état 2018 (circulaires 2017 et 2023) ; **lacune** : date
  et texte du passage du PCS de 1 % à 0,8 % (l'état 2015 reste en prose). Taux d'origine de 20 %
  non daté. Jargon « n'a pas été retrouvé » dans le rendu de `_impots_indirects` (vient de `tva.yml`).

## Pages minimales sur `socle.repere` (2026-12-06 : accises, taxe foncière ; enregistrement déclaré)

- Fait : `parametres:` d'après les étapes ; accises : `id:` sur 17 étapes et `etapes:` (plusieurs
  étapes au même jour) ; section des taux avant la chronologie dans `_droits_accises` et
  `_taxe_fonciere` (`DATE = "2026-12-01"`) ; `_droits_enregistrement` inchangée (tableau
  `tbl-enr-etat-2026` déjà présent), ses 20 paramètres sont déclarés seulement. Provenance « couche
  texte à encodage décalé » passée en `lecture:` (non publié). Détail :
  `socle-socio-fiscal/docs/notes/plan-helper-section-dispositif.md` § Étape 4.
- Reports : étapes à créer pour dater tabacs 36 % (ord. 2018-145), vente d'immeubles 6 % (2014) et
  4 % (2015, aujourd'hui daté de l'étape « barème constaté 2020-2023 »), crédit-bailleur 2 % (2015,
  daté 2024) ; non saisis : marbres et cosmétiques 2018, foncier 13 %/15 % des immeubles
  d'entreprise, constructions inachevées 15 %→10 % (2022), enregistrement sociétés 0,3 %/0,1 %,
  plus-value immobilière, 3 % hors BIC, publicité foncière 0,6 %. À relire : foncier entreprises
  9 % en 2025 (11 % supprimé « par erreur de graphie »), eau et cartouches datés « situation
  2024-2025 », date d'effet 2014 du foncier ; « couche texte » restant dans `smig.yml`.

## Reports de l'étape 5 du helper de section (socle, 2026-12-06)

Détail : socle-socio-fiscal/docs/notes/plan-helper-section-dispositif.md, « Étape 5 ».
- `data/instantanes.yml` capturé (3 entrées, environnement jetable openfisca-core 34) ; aucun écart loi/modèle.
- Après commit du socle : relever le verrou, rendre, golden (historiques des boissons et des bandes de douane
  transposés : bandes en lignes).
- Jargon dans le texte engendré (8 tournures : « couche texte », « texte non consulté », « n'a pas été
  retrouvé ») → `lecture` ou réécriture.
- ~~Tabacs 36 %, ventes 6 %/4 %~~ **fait (2026-12-06, non commité ; rendu et golden faits avec le socle local)** :
  tabacs 36 % au 2018-02-15 (`tabacs-2018#2`, annexe 2019) ; `vente_immeubles` 6 % au 2014-04-22 et 4 % au
  2015-04-14 (au lieu de 2020-01-01), `credit_bailleur` 2 % au 2016-01-04 (au lieu de 2024-01-01), rattachés à
  l'étape `mutation-2013` (#4, #2, #3) ; dates d'effet calculées (décret 61-175), JO non lus
  (`docs/notes/sourcage-etapes-tabacs-mutations.md`). Choix : 38 % gardé au 2018-01-01 (convention des
  annexes, la note DGI dit 2 janvier) ; 7 % gardé au 2013-04-24 (date de l'ordonnance ; effet calculé
  2013-05-19). Restent : JO de l'ordonnance 2018-145 introuvable ; lire les ordonnances 2013-280, 2015-206,
  2015-771 (CNDJ) ; crédit-bailleur 2013-2015 (5 % ou moitié du droit commun) non tranché ; boissons de
  l'ordonnance 2018-145 datées 2018-02-14 contre 2018-02-15 pour les tabacs (même texte) : harmoniser ;
  la page des droits d'enregistrement ne publie pas encore ses paramètres. Verrou du socle à relever.

## Premier plan de chapitre (étape 6 du helper de section, 2026-12-07)

- Fait : `docs/notes/fiscalite-impots-indirects-plan.yml` (patron SN) ; `_impots_indirects.qmd`
  inclut `_gen/indirects-*.md` : historique et continuités de la TVA, prélèvements communautaires
  (valeurs, sans glossaire), continuités de la douane, base législative. Les taux de TVA et les
  bandes du TEC restent dans les figures à onglets (`repere.en_vigueur`). Socle verrouillé à
  `1ee3ce0` ; `socle-verifier-tout` vert.
- ~~Suite : pages minimales en blocs de plan~~ : fait (2026-12-07) — accises, taxe foncière : un plan par page
  (`docs/notes/fiscalite-<dispositif>-plan.yml`, blocs valeurs, historique, continuités, base
  législative dans `_gen/`) ; socle verrouillé à `11728ea` ; `socle-verifier-tout` vert.

## Rendement par bloc de plan (socle `rendement`, 2026-12-07)

- Fait : `plan-macro.yml` (`unite`, `serie_prix: ci-ipc`, dénominateurs recettes fiscales et
  recettes totales et dons) ; bloc `{type: rendement, ref: droits-douane}` dans le plan des impôts
  indirects, à la place de la cellule écrite à la main ; figure `fig-rendement-douane` (% des
  recettes fiscales) ; golden re-capturé. Ancre `tbl-rendement-cat` remplacée par
  `tbl-rendement-douane` (aucun renvoi).
- 2026-12-07 : en-tête de colonne « Impôts sur le commerce extérieur » (`libelles` du
  rattachement, socle `Rattachement.libelles`) au lieu de « Rendement » ; golden re-capturé.
- Verrou relevé (socle a7d9ac0) ; `socle-verifier-tout --tout` OK.
- Reste : TVA sans série propre (ligne non isolée dans EDEN) ; séries 2018-2022 seulement
  (prolonger par le TOFE DGE/DPPSE 2018-2023 du catalogue).

## Historique de la sécurité sociale avant 2000 (NATLEX, 2026-12-08)

- Liste : `../sources-afrique-ouest/docs/notes/natlex-securite-sociale-avant-2000.csv` (colonne
  `pays` = `cote_ivoire`) : 39 textes 1968-1999 (dont 11 accords internationaux), texte intégral
  pour 3 seulement (`corpus/cote_ivoire/natlex/`). Repères : modifications du code de prévoyance
  sociale (lois 71-332, 88-1115, 94-436), plafond de cotisation retraite (décret 85-320 du
  23/04/1985), allocations familiales (décret 78-119), statut CNPS (décret 82-332).
- Le code de prévoyance sociale lui-même (loi 68-595 du 20/12/1968) n'a pas de notice NATLEX :
  à chercher au JO (LLMC-Digital ou ANOM, voir `precis-diffusion/docs/notes/sources-civ-mali.md`).
- Reste : retrouver les textes sans PDF au JO, puis en tirer taux, plafonds et dates d'effet pour
  l'historique sourcé (aujourd'hui à partir de 1999).

## Impôts sur salaires avant 2024 et TVA historique : deux sources versées (2026-12-09)

Sources : (1) Ministère du Budget, DGI, *Impôts et taxes en Côte d'Ivoire* (tableau synoptique),
**édition 2022** (113 p., PDF du 18/05/2022), URL publique ccge-ci.com, copie au corpus
`sources-afrique-ouest/corpus/cote_ivoire/dgi/dgi-2022-impots-et-taxes-synoptique.pdf` (capture.txt
et SHA256SUMS du dossier `dgi/`) ; (2) Banque mondiale DRD-227 (1987), déjà au corpus. Pages =
pages du PDF.

### Fait
- `dispositifs/impot-revenu.yml` : étape `1960-2023` scindée en `1960-1997` (`a_reconstituer`) et
  `cedulaires-1997-2023` (`verifie`, barèmes attestés au 31/12/1997 par le FMI SCR 98/46, p. 43-44,
  et en 2022 par la DGI, p. 18-22). IS 1,5 % de 80 % du brut ; CN 0 / 1,5 / 5 / 10 % (seuils
  mensuels 50 000, 130 000, 200 000) ; IGR R = [80 % B - (IS+CN)] x 85 %, R/N, impôt =
  R x t/(100+t) - k x N, seuils annuels 300 000 à 10 106 000. Paramètres `taux_is`, `bareme_cn`,
  `bareme_igr` (datés 1997-12-31, supprimés 2024-01-01).
- `dispositifs/tva.yml` : étape d'origine remplacée par `1960-1993` (DRD-227 : taux TTC par année,
  tableau 6 p. 27 ; trois taux p. 19) et `1994-2002` (BM 13115-CI p. 11 ; FMI p. 46 : 20 % / 11 % au
  31/12/1997 ; LF 2001 art. 6) ; DGI 2022 citée (18 % HT, 9 %, p. 47-48). `taux_normal` :
  1982 0,25 (équivalent HT de 20 % TTC), 1994 0,20, 2003 0,18 → **frise du taux normal possible**.
- `sources/textes-officiels.yml` : `dgi-impots-et-taxes-2022` ajouté **en fin de fichier** (rang 6
  de 2022 : clés existantes inchangées ; nouvelle clé cote_ivoire-2022-06, non sondée).

### Reste / lacunes
- **Date « 31 décembre 1997 » affichée « Depuis »** dans les tables de valeurs : c'est la première
  date ATTESTÉE, pas une date d'effet ; les barèmes étaient sans doute en vigueur avant. Trouver
  les textes d'origine (CGI ancien, LF) pour dater correctement.
- **Barème de l'IGR de 1988** (recherché) : non trouvé. Le FMI SCR 98/46 (p. 44 du PDF) donne
  seuils et taux nominaux au 31/12/1997, identiques à 2022 sauf le **dernier seuil (10 600 000 au
  FMI, 10 106 000 à la DGI ; la constante k de la DGI donne 10 106 000 → coquille probable du
  FMI)** ; il ne donne pas les constantes k ni le nombre de parts.
- **Tableau du nombre de parts (quotient familial de l'IGR)** : absent des deux sources.
- **CN, tranche 130 001-200 000** : la DGI 2022 (p. 20) imprime 1,5 %, le FMI 5 % ; retenu 5 %
  (coquille probable de la DGI), à confirmer sur le CGI.
- **Modifications entre 1997 et 2022** non recherchées (continuité supposée sur deux points).
- **TVA, taux majoré vers 1987** : DRD-227 incohérent (30 % TTC depuis 1982 p. 19, mais « actuel »
  26 % TTC = 35 % HT p. 44, ce que confirme le 35 % supprimé en 1994).
- **Taux réduit** : historique non saisi (moitié du taux normal TTC dès 1962 ; 11 % au 31/12/1997 ;
  taux unique en 2001 ; 9 % attesté fin 2011, la directive 02/2009/CM/UEMOA autorisant 5-10 %).
  La date `2003-01-01` du taux réduit de 9 % dans `tva.yml` n'est **pas sourcée** (à revoir).
- **Page `site/fr/fiscalite/_impot_revenu.qmd`** (encadré l. 38-42 et l. 158) dit encore les
  barèmes 1960-2023 introuvables : à réécrire (1997-2023 désormais chiffrés). Golden
  (`golden/contenu.json`) et `_gen/` non régénérés : à recapturer après relecture.
- Édition **2025** du même guide dans `~/projets/jo-cote-ivoire/2025/` (129 p.), non touchée.
- Modèle OpenFisca : écarts signalés dans `openfisca-cote-d-ivoire` (branche à créer
  `sources-dgi-2022`) — base de l'IGR sans déduction IS+CN ni facteur 85 %, IS et CN non modélisés
  avant 2024, taux de l'IGR arrondis (0,09 au lieu de 10/110…).

## OpenFisca Côte d'Ivoire, branche `sources-dgi-2022` (v1.2.0, 09/12/2026, non commitée)

Fait : IS et CN modélisés avant 2024 ; base de l'IGR conforme à la DGI 2022 ([0,8 B − (IS+CN)] × 0,85) ; taux
exacts t/(1+t) ; inversion net → brut exacte et vectorisée (points de rupture + `np.interp`, toutes périodes,
ITS 2024 compris) ; valeurs datées 1950 avec `attestee_le: 1997-12-31`. Reste :
- Valeurs par défaut avant les dates attestées : CN appliquée avant la loi 62-61 (1962) ; TVA avant 1982 (taux TTC
  annuels du DRD-227 non saisis, 25 % HT appliqué) ; taux réduit 9 % appliqué avant 2012 (11 % attesté en 1997).
- CN 130 001-200 000 : 5 % (FMI) retenu contre 1,5 % (DGI 2022, coquille probable) — à confirmer sur une 3e source.
- Constantes k de la DGI : écarts ≤ 25 F/part avec le barème exact (arrondis de la source).
- Pensions avant 2024 non imposées dans le modèle ; versements volontaires de retraite (≤ 6 %) non déduits.
- ITS 2024 : base brut − cotisations non vérifiée ; cotisation CMU (`sante_salarie`) ni déduite du net ni inversée ;
  inversion supposant l'absence de pension (cumul salaire + pension dans la base de l'ITS).
- Hypothèse d'un salaire mensuel constant (barèmes mensuels CN, ITS).
- Tableau des parts 1997-2023 non sourcé (règle confirmée par deux exemples de la note DGI 00026).
- IRF, IRC, IRVM indéfinis avant 2008 (préexistant). IS, CN et abattements non clos en 2024 (inutilisés ensuite).

## Imposition des salaires 1979-1997 (dépouillement du 09/12/2026)

Note : `../sources-afrique-ouest/docs/notes/civ-imposition-salaires-1980-1997.md` ; 13 PDF (FMI 1981-1996, BM 3113)
dans `corpus/cote_ivoire/historique/` (non versionné). Barème IGR de la loi de finances 1979, attesté de déc. 1980
à janv. 1986 (seuils sur revenu net d'IGR : 300 000 / 525 000 / 900 000 / 1 350 000 / 2 250 000 / 3 750 000 /
7 500 000), équivalent exact au barème 1992-2022 (réécrit sur le revenu avant IGR) ; 1987-1988 : « only minor
changes » en impôts directs (SM/89/230). Reste :
- Assiette de l'ITS et de la CN avant 1992 : 100 % du brut (résumés 1980-1986) ou 80 % ? Date du passage à 80 %.
- Formule R = [80 % B − (IS+CN)] × 85 % attestée seulement à partir de 1992 (avant : retraite 6 %, frais 15 %).
- Contribution de solidarité nationale de 1 % : statut en 1988 inconnu (temporaire jusqu'à fin 1983, écartée en
  1990, présente 1992-1995).
- Tableau des parts : jamais donné (plafond de 5 seulement).
- À obtenir : Guide fiscal et douanier 1985/1986 (HathiTrust, recherche seule → PEB) ; Marchés tropicaux 1988-1989 ;
  JORCI 1987-1988 (LLMC-Digital, ANOM, BnF) ; IMF eLibrary 96/6 (captcha) ; Gallica, theses.fr, HAL non interrogés ;
  version française des rapports FMI 1981-1982 (dans /tmp/imfarch, non dépouillée) ; pages en OCR seul à relire
  (1983, 1995, 1996).
- Repères : l'étape 1960-1997 d'`impot-revenu.yml` peut devenir « barème attesté 1980-1986 » ; OpenFisca : la date
  `attestee_le` peut reculer à 1980-12 (PR #94 ou suivante), avec l'incertitude d'assiette avant 1992.

## Impôts sur les salaires 1978-1997 (09/12/2026)

### Fait
- `dispositifs/impot-revenu.yml` : étapes `1960-1977` (`a_reconstituer`), `cedulaires-1978` (BM 3113,
  janv. 1978), `cedulaires-1979` (LF 1979 ; résumés FMI déc. 1980 à janv. 1986 ; 1987-1988 présumés
  inchangés, SM/89/230), `cedulaires-1992-2023` (ex-`cedulaires-1997-2023`, + SM/92/224 et SM/95/301).
  Paramètres `taux_is`, `bareme_cn`, `bareme_igr` datés 1978 et 1979 ; seuils IGR de 1978 convertis sur le
  revenu avant IGR (*interprété*). Page `_impot_revenu.qmd` : paragraphe et encadré mis à jour.
  Relevé : `../sources-afrique-ouest/docs/notes/civ-imposition-salaires-1980-1997.md`.
- Complément (09/12, non commité), pages relues sur l'image (`pdftoppm`) :
  - `cedulaires-1979` : + SM/83/93 (p. 25, « as at January 1983 », barèmes identiques, OCR confirmé) et
    SM/84/81 (p. 69 pivotée ; la date coupée se lit « as at January 1984 »).
  - `cedulaires-1992-2023` : + SM/96/276 (p. 64 : ITS 1,5 % de 80 % du brut, retraite déductible ≤ 10 % et
    300 000, barème CN 50 000 / 130 000 / 200 000 → 1,5 / 5 / 10 %). **L'IGR et la CSN n'y figurent pas**
    (p. 63-64 : 1.2.1 BNC puis 1.2.2-1.2.3, puis 1.3) ; cité pour IS et CN seulement.
  - `1960-1977` : la retenue à la source de l'IGR étendue aux salaires est confirmée pour la Côte d'Ivoire
    (FMI, *Surveys of African Economies*, vol. 3, ch. 8, p. imprimée 269, en-tête « IVORY COAST 269 », lu
    par la recherche plein texte archive.org, livre en prêt) mais par **le budget de 1968**, pas en 1969
    comme le disait le relevé : nature corrigée, texte ajouté. Même passage : impôt cedulaire sur les
    bénéfices porté de 25 à 32 %, TVA moyenne 28 % sur les importations. **À corriger dans le relevé**
    (`sources-afrique-ouest`, § 2.5 : « 1969 » → « budget de 1968 »).
  - `cotisations-sociales.yml` : nouvelle étape « CNPS — état attesté en janvier 1986 » (SM/86/128, p. 84,
    lu sur l'image) : PF 5,50 % et AT 2,50 % employeur, plafond annuel 840 000 ; retraite 1,80 % employeur,
    1,20 % salarié, sans plafond.
  - Golden recapturé (cotisations privé 18 → 21 cellules ; `_impot_revenu.html` 66 → 102, ce dernier dû
    surtout à la table de rendement de la section suivante, non commitée). Rendu fait avec
    `--with-editable ../socle-socio-fiscal` : avec le verrou actuel, `plan-macro.yml` (liste) échoue.

### Reste / lacunes
- **Contribution à la charge des employeurs** (taxe patronale) : aucun dispositif. Lu sur l'image, janv. 1986
  (SM/86/128, p. 84, CGI art. 67-75) : abattement forfaitaire de 20 % ; 12,5 % personnel local (9 BGF +
  1,5 BSIE + 2 ONFP), 20 % expatriés du privé (16,5 BGF + 1,5 BSIE + 2 ONFP) ; taxe d'apprentissage 1 %
  (loi 66-615 du 23/12/1966), même base et abattement, ONFP. Juin 1996 (SM/96/276, p. 65, lu sur l'image) :
  contribution employeurs 11,5 % sur les expatriés, apprentissage 0,5 %, « national contribution » 1,5 %,
  taxe additionnelle de formation continue 1,5 %. Réformes de 1991-1992 (9 → 4 → 2,5 %, SM/92/224 p. 122)
  déjà au relevé. → créer `dispositifs/contribution-employeurs.yml` (ou l'intégrer à un dispositif).
- Cotisations juin 1996 (SM/96/276, p. 65, lu sur l'image), à saisir en étape : PF 5,5 %, AT 2-5 % employeur,
  plafond annuel 840 000 ; retraite 2,4 % employeur, 1,6 % salarié, plafond mensuel 1 500 000.
- Assiette IS/CN avant 1992 (brut ou 80 %), formule du revenu imposable IGR avant 1992, CSN 1 % de 1984
  à 1991, nombre de parts selon la famille, barèmes 1960-1977.
- Sources : *Guide fiscal et douanier* 1985-1986 (HathiTrust, search-only), *Marchés tropicaux* 1988-1989,
  JORCI 1987-1988 (LLMC, ANOM, BnF) ; versions françaises des RED 1981-1982 (FMI, non dépouillées).
- openfisca-cote-d-ivoire : saisir les paramètres 1978-1991 (bareme IGR, CN, IS) — PR #94 fusionnée
  (barèmes 1997-2023), les dates antérieures restent à porter.

## Rendement des impôts sur le revenu 1981-1991 : relevés documentaires (09/12/2026, non commité)

### Fait
- `data/releves/ci-ir-personnes-1981-1985.yml` (FMI SM/86/128, tabl. XXVIII, p. 129 du PDF, ligne
  « Individual », millions convertis en milliards) et `ci-its-cns-igr-1987-1991.yml` (SM/92/224, tabl. 20,
  p. 77, ligne « Personal income (ITS/CNS/IGR) » ; 1988-1990 recoupés dans EBS/91/133, tabl. 7, p. 22).
  Les dix valeurs relues sur l'image de la page (`lecture: image`). Caches écrits par
  `socle-releves rafraichir` ; entrées `ci.ir_personnes_1981_1985`, `ci.its_cns_igr_1987_1991` du catalogue.
- `plan-macro.yml` : `impot-revenu` → `serie_rendement: [ci-ir-personnes-1981-1985, ci-its-cns-igr-1987-1991]`
  (segments, rupture marquée d'office en 1987). `_impot_revenu.qmd` : table `rendement_md` + encadré
  « Rendement récent à reconstituer ».

### Reste / lacunes
- **Déploiement : exige un nouveau verrou socle** (`uv lock --upgrade-package socle`) une fois le socle
  relu et commité (`socle-releves`, `serie_rendement` en liste). Avec le verrou actuel, `plan-macro.yml`
  ne se valide plus (liste refusée) : ne pas pousser ces changements avant le verrou.
- Golden à recapturer (`_impot_revenu.html` : cellules 66 → 102) après relecture.
- Ratio au PIB 1990-1991 calculé sur le PIB base 2015 (rétropolé, +38 % sur l'ancienne base) alors que les
  recettes sont celles publiées à l'époque : 1,7 % et 1,4 % contre ~2,4 % et ~2,2 % sur le PIB du tableau
  FMI (2 693 et 2 690 Md). À trancher : PIB `ci-pib-nominal-eden-long` (couvre 1960-2024, mais « ancienne
  série raccordée, non rebasée, saut 1989-1990 ») ou WEO (rétropolé base 2015, 1980-2024), ou pas de ratio.
- 1986 manque (SM/89/230, tabl. 13, recettes 1986-88, p. 65, non relevé) ; 1992-1997 : annexes
  statistiques SM/95/301 et SM/96/276 à dépouiller. 1981-1985 et 1987-1991 restent deux périmètres.
- Chronologie : `socle.plan.chronologie_rendement_md` disponible (colonne « Rendement » par étape) ; non
  branchée dans la page (golden), à décider.

## openfisca-cote-d-ivoire : barèmes 1978-1979 (PR #95, 09/12/2026)
- PR https://github.com/openfisca/openfisca-cote-d-ivoire/pull/95 ouverte (1.3.0), non fusionnée.
- Reports : assiette 80 % et formule R non sourcées avant 1992 (formule de 1992 appliquée par défaut) ;
  contribution de solidarité 1 % non modélisée ; pas de barème des parts avant 2024 ; cotisation retraite
  salariale de 1978 non sourcée (6,3 % dans le modèle, 1,2 % selon le FMI en janvier 1986 : à porter).

## Grandeurs pivots (2026-12-09, chantier veille/pivots de sources-afrique-ouest)
`pivots.lock.yml` (nouveau) épingle quatre pivots BCEAO du dépôt régional `../sources-afrique-ouest`
(fiche `docs/chaines/pivots.md` § Côte d'Ivoire) : `depenses-tofe-bceao-ci` (`ci-tofe-depenses`) et
`ihpc-bceao-ci` (`ci-ipc`) au 2025-03-19, `recettes-tofe-bceao-ci` (`ci-tofe-recettes`) et
`recettes-fiscales-tofe-bceao-ci` (`ci-recettes-fiscales`) au 2026-11-27 (export EDEN direct, partiel
2018-2022, que le cache reprend). Contrôle : `uv run --project ../socle-socio-fiscal socle-pivots --etat`.
- [ ] `depenses-tofe-bceao-ci` « en retard » sur l'export du 2026-11-27 : 2022 = 9 666,3 contre 9 666,4
  (arrondi) ; rester au 2025-03-19 (épingler le partiel retirerait 1960-2017 et 2023-2024 du contrôle).
- [ ] `ci-tofe-recettes` et `ci-recettes-fiscales` s'arrêtent en 2022 ; le miroir 2025-03-19 va à 2024
  (R1 2023-2024, recettes fiscales 2023 = 6 508,0) : prolonger le cache le jour où une page l'emploie.

## Convention de date

- **Dates (décision du 10/12/2026, voir socle `.pi/agents/modeliste.md`)** : date de la valeur = entrée en vigueur (obligatoire) ; sans clause d'effet, JO + délai légal (CIV 3 jours francs, décret 61-175 ; SN lois 70-14/2021-21 ; Mali à documenter). `official_journal_date` = date réelle du JO, absente si pas de JO ou inconnue ; signature, délai, raisonnement → `documentation`.


## Figures riches (2026-12-09, chantier « figures riches » du socle)
- [x] Toutes les figures des volumes passent par le composant riche du socle (onglets Graphique,
  Données exportables, Sources détaillées tirées de `catalog.yml` par `figtools_riche.charger_catalogue`) :
  rendement (`plan.rendement_onglets`), annexes PIB/comptes, salaire minimum (`figure_escalier_csv`,
  FCFA courants et constants, IHPC BCEAO). Include `_gen/*-rendement.md` retiré (même table dans
  l'onglet Données). `_freeze` régénéré, golden recapturé, `socle-verifier-tout` vert (`figures_riches : 0`).
- [x] Commit APRÈS poussée du socle et de socle-uemoa, avec `uv lock --upgrade-package socle-socio-fiscal
  --upgrade-package socle-uemoa` (les pages appellent les nouvelles fonctions). `.venv` local : socle en
  éditable, `uv sync --extra site` le rétablit.
- [x] PR modèle https://github.com/openfisca/openfisca-cote-d-ivoire/pull/99 (1.7.0, FUSIONNÉE le 10/12, 404c5b9 ; instantané recapturé, dispositif accises aligné au 2018-01-02, 41 chemins ajoutés accises/enregistrement/foncier) : AT/PF JO 1999 sur clé
  1999-09-06, PF 5,5 % avant 1999 (FMI SM/86/128), accises boissons/tabacs 2018-01-02. Fait.
- [ ] Sans chemin (repli sur la loi) : accises tsu_litre, tsu_kilogramme ; douane prelevements (modèle : seul prelevement_communautaire_de_solidarite) ; foncier irf_personnes_physiques — absents du modèle.
- [x] Rendu et golden des dispositifs alignés : faits avec le commit « figures riches » (même pages _impots_indirects) ; déploiement à la prochaine poussée.
- [ ] Taux AT minimal/maximal avant 1999 : texte non retrouvé (FMI 1986 donne 2,5 % unique).
- [ ] Autres paramètres droits_accises du modèle (cartouches, eau, marbres_vehicules, cosmetiques, tabacs_base_*, tabacs_solidarite, tabacs_sport) : dates non vérifiées.
