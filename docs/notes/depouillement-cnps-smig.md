# Dépouillement CNPS / CGRAE / SMIG — 2026-12-03

Méthode : `socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md`. Corpus de textes gratuits
(`~/projets/jo-cote-ivoire`, manifeste `sources/textes-officiels.yml`). Livrables :
`dispositifs/cotisations-sociales.yml`, `dispositifs/smig.yml`, `data/smig.csv`, 14 nouvelles
citations dans `sources/citations-jo.yml` (toutes `verifie`, page du PDF).

## 1. Passe hors ligne

- Requêtes : FTS `textes_fts` (`SMIG OR (salaire NEAR minimum) OR CNPS OR CGRAE`) — une ligne par
  fascicule, donc peu discriminant ; complété par `pdftotext -f N -l N | grep` page par page sur
  tous les PDF et par grep sur `ocr/*.txt` (motifs : SMIG, salaire minimum, taux, %, plafond,
  retenue, contribution).
- OCR complet ciblé (`socle-corpus ocr --liste`, 8 min 30) des quatre textes qui n'avaient que
  leur sommaire : loi 99-477 (1999-01), ordonnance 2012-303 (2012-02), décret 2012-365 (2012-03),
  ordonnance 2019-636 (2019-02) → statut `indexe_ocr`. Aucun PDF modifié.
- Lus : loi 99-477 p. 2-4, 6, 9 ; décret 2020-308 p. 1 ; fiche Recouvrement p. 1-2 ; guide
  employeur p. 10-12 ; communiqué plafonds 2023 ; ordonnance 2012-303 p. 1, 13, 43 ; décret
  2012-365 p. 1, 5, 9, 10, 13 ; ordonnance 2019-636 p. 1-2, 5 ; annexe fiscale 2017 p. 25.
- Vérifications visuelles (pdftoppm 150 dpi, recadrage) : loi 99-477 p. 2-3 ; décret 2020-308
  p. 1 ; ordonnance 2012-303 p. 43 ; décret 2012-365 p. 5, 9, 10, 13 ; arrêté RSTI p. 1 et 3 ;
  AF 2017 p. 25. **Erreur d'OCR rattrapée** : décret 2012-365 art. 61 (ambassadeurs), l'OCR lit
  « 15,67 % », l'image porte **16,67 %**.

### Découverte : fichier SGG mal nommé

L'entrée `decret-2013-791` (clé `cote_ivoire-2013-02`, fichier SGG
`1399281886Decret_N_2013_791…`) contient en réalité le **décret n° 2013-711** du 18 octobre 2013
(téléphone au volant). Le SGG a interverti les fichiers : le décret SMIG est publié sous
`1399281753Decret_N_2013_711_du_18_octobre_2013.pdf` (ajouté : `decret-2013-791-sgg`,
`cote_ivoire-2013-03`). Entrée d'origine laissée en place (ne pas réordonner le manifeste),
avec un commentaire d'avertissement.

## 2. Passe web (sites nationaux, HEAD puis GET, ≥ 3 s, UA du socle)

Ajoutés au manifeste (fin de fichier), puis `sonder` (2012, 2013, 2020, 2021), `telecharger
--liste`, `indexer`, `ocr --liste` (arrêté RSTI, scan) :

| Clé | Texte | Source |
|---|---|---|
| 2012-04 | Ordonnance n° 2012-03 du 11-1-2012 (art. 22 : retraite 14 %, 12 % en 2012, 55/45) | eRegulations CI (CEPICI) — copie **ressaisie** par un cabinet privé (RMO Jobcenter) |
| 2012-05 | Communiqué du Conseil des ministres du 11-1-2012 (8 → 12 → 14 %) | gouv.ci |
| 2013-03 | Décret n° 2013-791 du 20-11-2013 (SMIG 60 000) | web.sgg.gouv.ci |
| 2020-04 | Arrêté n° 2020-065/MEPS/CAB du 16-7-2020 (RSTI : planchers, plafond 180 000) | cnps.ci |
| 2021-03 | CNPS, Guide de l'assuré social (plafond retraite 2 700 000 ; 7,7 / 6,3 %) | cnps.ci |

Consultée sans téléchargement : page du ministère de la Fonction publique (CGRAE : 6 % + 12 %
jusqu'en 2011 → 8,33 % + 16,67 %), utilisée en `annonce` pour la période antérieure à 2012.
Impasses : `dcf.ci` (seule copie repérée du décret 2022-986) injoignable (deux délais dépassés) ;
`www.sgg.gouv.ci/photo_doc` (certificat expiré) — la même pièce est sur `web.sgg.gouv.ci` ;
`gouv.ci` liste des Conseils des ministres en JavaScript (communiqué du 21-12-2022 non récupéré).
Aucune source CLEISS/FMI/BM utilisée.

## 3. Lignées obtenues

### Cotisations CNPS, salariés (taux en % du salaire brut)

| Période | PF | AM | AT/MP | Retraite (empl. / sal.) | Plafond mensuel PF-AM-AT | Plafond retraite | Plancher |
|---|---|---|---|---|---|---|---|
| 1999-2011 | 5 (5,75 dont AM) | 0,75 | 2-5 | 8 en 2011 (taux antérieurs et répartition par décret, ≥ 50 % employeur) | par décret | par décret | SMIG |
| 2012 | 5 | 0,75 | 2-5 | 12 (55 / 45) | non établi | non établi | SMIG |
| 2013-2022 | 5 | 0,75 | 2-5 | 14 (7,7 / 6,3) | 70 000 | 1 647 315 puis 2 700 000 (date de passage inconnue) | SMIG |
| 2023- | 5 | 0,75 | 2-5 | 14 (7,7 / 6,3) | 75 000 | 3 375 000 | 75 000 |

PF, AM, AT : charge exclusive de l'employeur. Plafond retraite = 45 × SMIG.

### Travailleurs indépendants (RSTI, 2020-)
12 % du revenu déclaré (9 % vieillesse + 3 % maladie-accident-maternité), plafond 180 000 FCFA ;
retraite complémentaire 9 % au-delà ; planchers 30 000 à 150 000 FCFA selon la catégorie.

### CGRAE (agents de l'État)
Jusqu'en 2011 : 6 % agent + 12 % État (`annonce`). Depuis le 1-1-2012 : 8,33 % + 16,67 %
(fonctionnaires, militaires, non-titulaires, ambassadeurs).

### SMIG mensuel (`data/smig.csv`)
36 607 FCFA (date d'effet inconnue) → 60 000 (décret 2013-791, 20-11-2013) → 75 000 (décret
2022-986, 1-1-2023).

## 4. Restes (payants ou introuvables en libre accès)

- Journal officiel (abonnés) : décret de taux retraite et sa répartition avant 2012 ; Code de
  prévoyance sociale antérieur à 1999 ; décret fixant le plafond retraite de 2 700 000 FCFA (et sa
  date) ; décret fixant le SMIG à 36 607 FCFA et SMIG antérieurs ; texte officiel de
  l'ordonnance 2012-03 (seule une copie ressaisie est libre) ; texte du décret 2022-986.
- Textes CGRAE antérieurs à 2012 (taux de 6 % / 12 %).
- Hors périmètre, non traités : couverture maladie universelle (CMU, CNAM), SMAG agricole, SMIG
  horaire, salaires minima catégoriels.
