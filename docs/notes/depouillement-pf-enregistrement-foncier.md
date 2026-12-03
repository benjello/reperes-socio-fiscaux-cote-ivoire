# Dépouillement prestations familiales / droits d'enregistrement / impôt foncier — 2026-12-03

Méthode : `socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md` et
`sources-citations-datation.md`. Corpus de textes gratuits (`~/projets/jo-cote-ivoire`, manifeste
`sources/textes-officiels.yml`). Livrables : `dispositifs/prestations-familiales.yml` (5 étapes),
`dispositifs/droits-enregistrement.yml` (8 étapes), `dispositifs/taxe-fonciere.yml` (5 étapes),
24 nouvelles citations dans `sources/citations-jo.yml` (toutes `verifie`, page du PDF), 7 textes
ajoutés au manifeste. Aucun PDF modifié.

## 1. Passe hors ligne

- Extraction `pdftotext -layout` page par page de tous les PDF du corpus (6 148 pages) puis grep
  (allocations familiales, prénatales, maternité ; enregistrement, mutation, bail, 760, 754, 735 ;
  foncier, patrimoine foncier, propriétés bâties) ; grep sur `ocr/*.txt` pour les scans.
- Localisation des pages dans les scans (AF 2012, AF 2017) par `tesseract` sur des rendus 100 dpi
  (l'OCR du corpus n'a pas un saut de page par page du PDF).
- Vérifications visuelles (pdftoppm 150 dpi, recadrage) : loi 99-477 p. 6 ; AF 2012 p. 66-67
  (art. 17), 75 et 77 (art. 21) ; AF 2017 p. 26-29 (art. 3) et 34 (art. 6).
  **Erreurs d'OCR rattrapées** (AF 2017, barème des successions, art. 735) : l'OCR lit « 12 »,
  « 47 », « 57 », « 107% » ; l'image porte **1 %, 4 %, 5 %, 10 %**.
- Trouvés hors ligne : Code de prévoyance sociale (art. 38-62) ; guide de l'assuré CNPS 2021
  (montants PF) ; AF 2012 (mutation 10 %, crédit-bail ; note foncière) ; AF 2017 (successions,
  droits sociaux 1 %) ; **AF 2019 art. 4** (« réduit de 10 % à 7 %, puis à 6 % et enfin à 4 % » ;
  échanges 6 → 3 %, 5 → 2 %) ; AF 2020 art. 8, AF 2022 art. 16, AF 2024 art. 2 et 7, AF 2025
  art. « 29 », AF 2026 art. 16, 18, 34 (impôt foncier) ; DGI « Système fiscal » 2024 et « Impôts et
  taxes » 2025 ; Doctrine 2022 p. 349.

## 2. Passe web (sites nationaux, ≥ 3 s, UA du socle)

Ajoutés en fin de manifeste puis `sonder` (2015, 2017, 2018, 2020, 2022, 2024), `telecharger
--liste` (7/7), `indexer` (7 indexés, aucun scan) :

| Clé | Texte | Source |
|---|---|---|
| 2015-01 | Communiqué du Conseil des ministres du 22-4-2015 (ratification ord. 2015-206, art. 760) | gouv.ci |
| 2017-03 | Communiqué du Conseil des ministres du 26-7-2017 (AF 2 500 F au 1-1-2015, 5 000 F au 1-7-2016) | gouv.ci |
| 2018-02 | CNPS, dépliant « Prestations familiales » (édition 2018) | cnps.ci |
| 2020-05 | DGI, Barème de coûts en matière d'enregistrement (2020) | dgi.gouv.ci |
| 2022-03 | CNPS, fiche « Allocations familiales » | cnps.ci |
| 2022-04 | CNPS, bulletin statistique PF juin 2022 (revalorisation 2016 : 2 500 → 5 000 F) | cnps.ci |
| 2024-05 | CNPS, fiche « Les allocations de maternité » | cnps.ci |

Consulté sans téléchargement : **CGI 2026 en HTML** (`dgi.cgici.com/V2026/page-40, 41, 42, 43,
177.html` ; le dossier `V2026` est donné par `index_P1.js`, la table article → page par
`js/ArticleLink.js`). Ses notes d'historique donnent les textes modificatifs (ord. 2013-280,
2014-163, 2015-206 pour l'art. 760 ; AF 2014 art. 9-11 pour les art. 156 et 158) et des versions
antérieures des articles. Repérages non nationaux, utilisés seulement en `annonce` : transcription
de l'ord. 2014-163 par une étude notariale (« remplacer 7 % par 6 % ») ; propos du DG de la CNPS
(1 500 F avant 2015) rapportés par abidjan.net ; numéro du décret 2017-486 relevé sur NATLEX.
Impasses : `cotedivoire.eregulations.org` (protection Cloudflare, 404 en lecture automatique) ;
SGG (`web.sgg.gouv.ci`, sous-catégories 2 et 4) ne publie pas les ordonnances 2013-280/2014-163/
2015-206 ; communiqués du 24-4-2013 et du 22-4-2015 sans les taux. Annexes fiscales 2013-2016
toujours absentes des sites DGBF/budget.

## 3. Lignées obtenues

### Prestations familiales CNPS (salariés)

| Période | Allocation familiale (par enfant et par mois) | Source |
|---|---|---|
| … – 2014 | 1 500 F (`annonce`, presse) | — |
| 1-1-2015 | 2 500 F | CCM 26-7-2017 p. 3 |
| 1-7-2016 – | 5 000 F, payés par trimestre | CCM 26-7-2017 p. 3 ; CNPS 2018-2024 |

Âges : plus d'un an et moins de 14 ans ; 18 ans en apprentissage ; 21 ans études ou infirmité (loi
99-477 art. 49). Autres prestations (constatées 2018-2024, date d'effet inconnue) : prénatales
3 000 + 6 000 + 4 500 F ; maternité 18 000 F (9 000 / 4 500 / 4 500) ; foyer du travailleur
18 000 F par enfant (trois premiers) ; IJ maternité = salaire, 14 semaines (+3) ; conditions :
3 mois de travail, mariage légal (OPP pour la mère célibataire).

### Droits d'enregistrement (principaux taux)

| Acte | Avant 2012 | 2012 | 2013 → 2015 | 2017 → 2023 | 2024 → |
|---|---|---|---|---|---|
| Vente d'immeubles (art. 760) | 10 % | 10 % | 7 % → 6 % → 4 % (`annonce` pour les dates) | 4 % | 4 % (+ cessions hors notaire) |
| Crédit-bail : achat / levée d'option | 10 % / 10 % | 5 % / 1 % | 2 % (moitié) / 1 % | idem | idem |
| Bail à durée limitée / illimitée | 2,5 % / 10 % | 2,5 % (1,5 % crédit-bail) / 10 % | idem | idem | idem |
| Fonds de commerce | 10 % | | | 10 % | 10 % |
| Échange d'immeubles (sans / avec retour) | 6 % / 5 % | | | 3 % / 2 % dès 2019 | 3 % / 2 % |
| Formation de sociétés (art. 754) | dégressif | | | 0,3 % jusqu'à 5 Md, 0,1 % au-delà (seuil bas de 10 M selon DGI) | idem |
| Cession de droits sociaux | droit fixe | | 1 % dès 2016 | 1 % | 1 % |
| Successions, ligne directe | jusqu'à 45 % avant 2017 (tous liens), abattement 20 M | | | 1 / 2,5 / 4 / 5 % dès 2017, abattement 100 M | idem |
| Droit fixe (meubles, actes innomés) | 18 000 F | | | 18 000 F | 25 000 F |

### Impôt foncier

| Impôt | 2014-2023 | 2025 | 2026 |
|---|---|---|---|
| Revenu foncier (VL) | 3 % ; 4 % personnes morales | idem | idem |
| Patrimoine bâti productif (VL) | 9 % ; 11 % personnes morales | 9 % (11 % supprimé par erreur) | 9 % ; 11 % |
| Habitation principale, rés. secondaire, vacants | 3 % de la VL (4 % vacants PM) | 0,5 % valeur marchande | 0,5 % valeur marchande |
| Immeubles des entreprises affectés à l'activité | 15 % de la VL (10 % inachevés dès 2022) | 0,5 % valeur marchande | 13 % « à partir de la valeur marchande » |
| Non bâti urbain | 1,5 % valeur vénale (0,75 % San Pedro) | 1 % valeur marchande | 1 %, hausse plafonnée 10-25 % vs 2024 ; San Pedro 0,40 % |
| TVHA | 2 % VL | 2 % VL | 0,2 % valeur marchande |

Avant 2014 : 11 % droit commun, 4 % habitation, 15 % entreprises (note de présentation AF 2012,
non suivie d'effet sur les taux) — `a_reconstituer`. 2024 : réforme valeur marchande (AF 2024
art. 7) suspendue pendant l'année.

## 4. Points non résolus

- Dates exactes des baisses 10 → 7 → 6 → 4 % (ordonnances 2013-280, 2014-163, 2015-206 : JO).
- Art. 754 : seuil de 10 millions (DGI 2020, 2022, 2024) contre « de zéro à cinq milliards » (CGI,
  DGI 2025) ; régime des petits capitaux (ord. 2013-281) à vérifier.
- Barème DGI 2020 : « 3 % lorsque le vendeur est une personne non soumise au BIC » — non retrouvé
  dans le CGI.
- Plus-value immobilière (art. 762) : 15 % (dépliant 2025) contre 17 % d'une base forfaitaire de 20 %
  (CGI, AF 2025 art. 37) — AF 2025 art. 37 non relu.
- AF 2026 : coexistence du 13 % « à partir de la valeur marchande » et du 0,5 % ; numéro de
  l'article foncier de l'AF 2025 (29 dans le PDF, 28 ailleurs).
- DGI « Système fiscal » 2024 : taux d'échange périmés (4 % / 10 %).

## 5. Restes (payants ou introuvables en libre accès)

- Journal officiel (abonnés) : décrets fixant les montants des prestations familiales avant 2015
  et la date d'effet des montants prénatales / maternité / foyer ; décret n° 2017-486 ; ordonnances
  2013-280, 2014-163, 2015-206 ; arrêté de 1955 et lois de 1964 et 1968.
- Annexes fiscales 2013, 2014, 2015, 2016 (dont AF 2014 art. 9-11 sur les taux fonciers et AF 2016
  art. 12 sur les droits sociaux) et antérieures à 2012 (barèmes de successions, taux fonciers
  d'avant 2012).
- CGI historiques (éditions vendues) : seule la version HTML 2026 est gratuite.
