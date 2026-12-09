# Backlog — mise à jour du modèle depuis les repères (09/12/2026)

Patch du modèle : `/tmp/civ-ajour-1.5.0.patch` (texte de PR : `/tmp/civ-ajour-1.5.0-PR.md`), branche
`sources-mise-a-jour-reperes`, version 1.5.0. Git bloqué par le harnais : worktree, commit, push et PR
restent à faire.

## Corrections à faire dans les dispositifs (dates de signature prises pour dates d'effet)
- `droits-enregistrement` : vente d'immeubles 7 % datée 2013-04-24 (signature de l'ord. n° 2013-280) →
  2013-05-19 (effet calculé, note sourcage-etapes-tabacs-mutations) ; étape `mutation-2013` idem.
- `droits-accises` : étape `boissons-2018-ordonnance` 2018-02-14 (signature de l'ord. n° 2018-145) →
  2018-02-15 comme les tabacs, ou date d'effet à établir ; `petrole-2014` 2014-02-04 = signature de
  l'ord. n° 2014-50 (date d'effet à établir).
- `cotisations-sociales` : RSTI 2020-03-04 = signature du décret n° 2020-308 (JO du 18/05/2020) ;
  étape 1999-08-02 = signature de la loi n° 99-477 (JO du 02/09/1999).
- `smig` : 2013-11-20 = signature du décret n° 2013-791, qui n'a pas de date d'effet (« publié au JO ») ;
  date d'effet à établir (JO).
- `prestations-familiales` : étape 1999-08-02 (même remarque que la loi n° 99-477).
- `tva.taux_reduit` : socle-ecarts lit la valeur à 2003-01-01 (date de l'étape `tva-cgi`) alors que
  le dispositif écrit 2011-12-28 ; le modèle est aligné sur 2003-01-01 + `attestee_le` 2011-12-28 :
  remettre la clé de valeur à 2003-01-01 et noter l'attestation.
- `droits-douane.prelevements` : RS 1 % et PCC 0,5 % sont établis dès le 2015-01-01 (circulaire
  n° 1687) ; le modèle les date de 2015, les repères de 2018.
- `droits-enregistrement` / `droits-accises` : valeurs datées 2011-12-31, 2020-01-01, 2024-01-01 =
  dates d'attestation, pas d'effet (le modèle : 1950 + `attestee_le`).

### Traitement du 10/12/2026 (convention de date du 10/12/2026 ; rien commité)

Droit commun ivoirien vérifié : décret n° 61-175 du 18/05/1961, art. 1er (JORCI du 08/06/1961,
p. 813, lexterra.ci) — lois, ordonnances, décrets « exécutoires … trois jours francs après leur
publication au Journal officiel ». La règle 3 de la convention (« entrée en vigueur de droit commun »)
a donc été appliquée comme **JO + trois jours francs** (comme le modèle pour 2013-05-19), la date de
signature restant dans le titre et la date de JO citée dans la nature. **À confirmer par l'utilisateur** :
si la règle 3 doit se lire à la lettre (date de parution au JO), remplacer 2013-05-19 → 2013-05-15,
1999-09-06 → 1999-09-02, 2020-05-22 → 2020-05-18 (et 2014-04-22, 2015-04-14, 2016-01-04 → JO).

- [x] `droits-enregistrement` : vente d'immeubles 7 % et étape `mutation-2013` 2013-04-24 → **2013-05-19**
  (JO n° 03 spécial du 15/05/2013 d'après les index, + 3 jours francs) ; décret n° 61-175 ajouté aux
  textes (5e texte, indices `#n` inchangés). Règle 3.
- [x] `droits-accises` : `boissons-2018-ordonnance` 2018-02-14 → **2018-02-15** (aligné sur les tabacs
  et le modèle ; JO introuvable). `petrole-2014` : **2014-02-04 gardé** comme borne inférieure,
  marqué « signature, date d'effet à établir » (JO de l'ord. n° 2014-50 introuvable ; ratification
  au Conseil des ministres du 01/10/2014). Règle 3.
- [x] `cotisations-sociales` : 1999-08-02 → **1999-09-06** (JO 02/09/1999 + 3 jours francs ; art. 169 :
  ressources de la branche retraite « pour compter du 1er janvier 1999 », noté) ; RSTI 2020-03-04 →
  **2020-05-22** (JO 18/05/2020 + 3 jours francs ; décret sans clause d'effet, vérifié). Règle 3.
- [x] `prestations-familiales` : 1999-08-02 → **1999-09-06**. Règle 3.
- [x] `smig` : **2013-11-20 gardé** (borne inférieure), marqué signature ; JO du décret n° 2013-791
  introuvable (SGG, NATLEX, juriafrica inaccessible, codinorm). Règle 3 en attente du JO.
- [x] `tva.taux_reduit` : déjà à 2003-01-01 dans l'arbre (commentaire : attesté au 28/12/2011),
  conforme au modèle (PR 1.5.0) ; rien à changer. Valeur 2026-01-17 : **date d'effet** confirmée
  (communiqué DGI du 16/01/2026 : ord. n° 2026-03 signée le 07/01, publiée le 16/01, « en vigueur à
  compter du samedi 17 janvier 2026 ») ; nature précisée. Règle 1.
- [x] `droits-douane.prelevements` : ajout de l'état **2015-01-01 {RS 1 %, PCC 0,5 %}** (circulaire
  n° 1687, p. 1) ; PCS 0,8 % / PUA 0,2 % au 2018-01-01 notés comme attestés.
- [x] Dates d'attestation (enregistrement 2011-12-31, 2020-01-01, associations et immeubles à
  l'étranger 2024-01-01 ; accises eau et cartouches 2024-01-01) : **gardées** (socle.repere rattache
  le 1950 du modèle à la date saisie ; il n'y a pas de clé `attestee_le` dans un dispositif),
  commentées « date d'attestation, pas d'effet ».
- [x] `impot-revenu` 1978 : vraie date d'effet introuvable (FMI, BM 3113, CGI 2026 sans historique
  pour les art. 115-120 et 243) → **1978-01-01 gardé**, marqué attestation dans la nature et en
  commentaire (modèle PR 1.4.0 : 1950 + `attestee_le` 1978-01-01). Formulations « n'ont pas été
  retrouvés » de l'étape 1979 et 1992 reformulées (jargon bloquant pour `editorial`).

### Corrections à porter au modèle (PR sourcée, pas faites)
- `prelevements_sociaux/prestations_familiales.yaml`, `accidents_du_travail/taux_minimal.yaml`,
  `taux_maximal.yaml` : `attestee_le: '1999-08-02'` (signature) → `1999-09-06` (effet, JO 02/09/1999
  + 3 jours francs, décret n° 61-175) ; ajouter `official_journal_date` (1999-09-02).
- `droits_enregistrement/vente_immeubles.yaml` : `official_journal_date: {2013-05-19: 2013-05-15,
  2014-04-22: 2014-04-18, 2015-04-14: 2015-04-10}` ; `credit_bailleur.yaml` : `{2016-01-04: 2015-12-31}`.
- `droits_enregistrement/associations.yaml`, `immeubles_etranger.yaml` : 2024-01-01 est une date
  d'attestation (DGI, Impôts et taxes 2025, p. 70-78), pas d'effet → 1950 + `attestee_le` 2024-01-01.
- `droits_accises/boissons.yaml` : rien (déjà 2018-02-15). TSU, SMIG, RSTI : toujours absents
  (RSTI désormais datable : 2020-05-22, décret n° 2020-308, art. 6, JO 18/05/2020 p. 581).
- Doublon : `impots_indirects.droits_douane.redevance_statistique` (2007 + `attestee_le` 2015) et
  `prelevements_communautaires.redevance_statistique` (2015-01-01) — à unifier.
- `impot_revenu.impot_salaires`, `contribution_nationale`, barème IGR : `socle-ecarts --references`
  signale 3 conflits au 2024-01-01 (loi : supprimés par l'ord. n° 2023-719 ; modèle : continus) →
  clore au 2024-01-01 ou arbitrer (modéliste).

### Reports
- JO à trouver : ord. n° 2014-50 (TSU), décret n° 2013-791 (SMIG), ord. n° 2018-145 ; lire les JO
  des ord. n° 2013-280, 2014-163, 2015-206, 2015-771 (dates identifiées par index seulement).
- `data/smig.csv` garde 2013-11-20 (hors périmètre) ; à revoir avec le JO.
- Blocs `site/fr/fiscalite/_gen/*` non régénérés (restaurés à HEAD après `socle-verifier-tout`) :
  la prochaine passe `socle-engendrer` / rendu les mettra à jour.

## Chemins à ajouter aux `parametres` (capture du modèle)
`prelevements_obligatoires.impots_indirects.droits_accises.<id>`,
`prelevements_obligatoires.droits_enregistrement.<id>`, `prelevements_obligatoires.impot_foncier.<id>`
(IRF des personnes physiques : `prelevements_obligatoires.impot_revenu.foncier`),
`prelevements_obligatoires.impots_indirects.prelevements_communautaires.{redevance_statistique,
prelevement_communautaire_cedeao, prelevement_communautaire_solidarite, prelevement_union_africaine}`.

## Lacunes (modèle)
- Non repris faute de date d'effet : SMIG (2013), TSU pétrolière (2014), RSTI (2020), barème des
  prestations familiales autres que l'allocation familiale (attesté 2018-2024, sans date), pension
  minimum CNPS 2025 (statut annonce), allocation familiale de 1 500 F avant 2015 (propos de presse).
- Paramètres sans variable : accises, enregistrement, foncier (hors IRF), prélèvements
  communautaires, CGRAE, allocations familiales.
- IRF : 3 % daté 2008 sans texte ; taux des entreprises (4 %) non utilisé par la formule.
- PR #96 vérifiée : 2012-01-11 est bien une date d'effet (ord. n° 2012-03, art. 22 : 12 % « de la date
  de signature » au 31/12/2012) ; plafonds 2023-01-01 confirmés (communiqué CNPS : « à compter du
  1er janvier 2023 »). Seule remarque : `attestee_le: '1999-08-02'` (PF, AT) est la signature de la
  loi n° 99-477, publiée au JO du 02/09/1999 — à remplacer par 1999-09-02 si l'on veut une date où la
  valeur est en vigueur.
- Impôt sur le revenu : IS, CN, IGR et ITS sont retenus à la source sur les salaires (date de la paie) ;
  pas de décalage revenus/impôt à corriger. IRF et IRC : variables annuelles sur l'année des revenus.

### Modèle 1.6.0 (réconciliation, 10/12/2026) — patch prêt, git bloqué

Patch `/tmp/civ-reconciliation-1.6.0.patch` (contre origin/master 1.5.0, `make test` vert), texte de PR
`/tmp/civ-reconciliation-1.6.0-PR.md`. Reste : worktree, commit, push sur benjello, PR (git bloqué par le harnais).
Reports : doublon PCS (`droits_douane.prelevement_communautaire_de_solidarite` 1 % depuis 2007 vs
`prelevements_communautaires.prelevement_communautaire_solidarite` 0,8 % au 2018) à unifier ; RS 2007-2014
(TEC UEMOA) non saisie ; JO du crédit-bailleur (n° 21 spécial du 31/12/2015) à vérifier ; JO de l'ord.
n° 2018-145, du décret SMIG n° 2013-791 et de l'ord. n° 2014-50 introuvables (pas d'official_journal_date) ;
RSTI (JO 18/05/2020) absent du modèle.
