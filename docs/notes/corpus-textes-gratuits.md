# Corpus de textes officiels ivoiriens gratuits — 2026-12-03

Le JO ivoirien n'est pas en libre accès (`corpus-jo-sgg.md`). Consigne de l'humain : « faire au
mieux avec le gratuit ». On a donc constitué un corpus de **textes** officiels (lois, ordonnances,
décrets, annexes fiscales, circulaires, notes DGI, documents CNPS) publiés gratuitement par des
**institutions ivoiriennes**, indexé avec le moteur générique `socle.corpus`.

- Manifeste des textes : `sources/textes-officiels.yml` (49 textes au 2026-12-03 après les
  dépouillements thématiques ; 35 au premier repérage ; champs id, titre, nature,
  date, annee, url_pdf, url_page, source).
- Connecteur : `src/reperes_cote_ivoire/jo_corpus.py` (lit le manifeste, aucune requête réseau ;
  numéro = rang du texte dans son année). Manifeste moteur : `corpus.yml`.
- Destination : `~/projets/jo-cote-ivoire` (hors git) — 49 PDF, 92 Mio, `corpus_cache.db`,
  `provenance.csv`, `ocr/`.
- Politesse : ~60 requêtes au total (repérage + HEAD + GET), 3 s entre requêtes, User-Agent du
  socle. Pas d'aspiration : seuls les textes fiscaux et sociaux utiles.

## Sources gratuites trouvées (par organisme)

| Organisme | Site | Ce qui est gratuit | Textes retenus |
|---|---|---|---|
| DGBF (ministère chargé du Budget) | dgbf.ci/loi-de-finances-initiale/ | LF initiales 2012-2026 et leurs annexes (annexe fiscale 2012, 2017, 2018, 2023-2026) | 13 |
| Ministère du Budget | budget.gouv.ci/doc/loi/ | annexes fiscales 2020 et 2022 ; liste API (2023 seulement) | 2 |
| Trésor (DGTCP) | tresor.gouv.ci | annexe fiscale 2019 | 1 |
| Ministère des Finances | finances.gouv.ci/lois-des-finances | catégories annuelles 1960-2012, presque toutes VIDES (2001, 2002, 2004, 2012 seulement) ; LF 2002 sans annexe fiscale | 1 |
| DGI | dgi.gouv.ci (application Angular ; fichiers sous /assets/documents/) | notes de doctrine 2022 et 2024, « Impôts et taxes » (éd. 2025), « Le système fiscal ivoirien » (2024), communiqués (fne.dgi.gouv.ci) | 6 |
| Douanes | douanes.ci (/info/tec, base documentaire) | circulaires TEC (1687, 1883, 2258…), Code des douanes, tarif enrichi | 3 |
| CNPS | cnps.ci (textes légaux, guides) | loi 99-477, ordonnance 2019-636, décret 2020-308 (extrait du JO), guide employeur, communiqué plafonds 2023 | 6 |
| SGG | web.sgg.gouv.ci/publications/sous-categorie/2 et 4 | textes isolés 2006-2013 (SMIG 2013, pensions CGRAE 2012) | 3 |
| Assemblée nationale | assnat.ci/IMG/pdf/ | LF et annexe fiscale 2020 (doublon budget.gouv.ci), magazine (non retenus) | 0 |

Repéré mais non retenu : DGI ebooks « Flip PDF » (annexes fiscales 2025-2026, BODGI, doctrine
2026 : pages images, pas de PDF téléchargeable) ; `dgi.cgici.com` (CGI 2026 consultable en HTML,
édité pour la DGI, sans PDF) ; DGI « Présentation générale … 2022 » (404) ;
`igf.finances.gouv.ci` (« accès interdit »).

## Ce qui reste payant ou introuvable en libre accès

- **Journal officiel** (SGG, abonnés) et **CNDJ** (abonnement) : seule voie pour les textes
  originaux (ordonnance n° 2023-719, LF 2003, loi 62-61, décrets de taux CNPS).
- **CGI en PDF** : aucune édition (actuelle ou ancienne) sur un site national ; l'édition DGI est
  vendue (ISBN) ; en ligne seulement en HTML (`dgi.cgici.com`). Les barèmes IS/CN/IGR d'avant 2024
  ne sont donc pas accessibles gratuitement.

## Bilan de l'indexation

**État recompté (cache `corpus_cache.db`, 2026-12-03)** : 49 textes — 35 `indexe`, 13
`indexe_ocr`, 1 `indexe_sommaire` (note DGI 053). Les 14 textes ajoutés après le premier repérage
sont décrits dans `depouillement-cnps-smig.md`, `depouillement-pf-enregistrement-foncier.md` et
`depouillement-retraites-accises.md` ; le tableau des organismes ci-dessus décrit le premier
repérage seulement.

Premier repérage, 35 textes : 23 `indexe` (couche texte native), 7 `indexe_ocr` (OCR complet), 5
`indexe_sommaire` (OCR des 2 premières pages : loi 99-477, CGRAE 2012-303/365, ordonnance
2019-636, note DGI 053). Interventions manuelles sur le cache, à connaître :

1. Trois annexes fiscales (2012, 2017, 2018) avaient une couche texte en **polices non
   décodables** (indexées mais illisibles) : statut forcé à `scan_sans_texte` puis
   `socle-corpus ocr --liste` (OCR complet, 13 min). La LF 2021 (budget seul, sans annexe
   fiscale) est dans le même cas et n'a pas été OCRisée.
2. Deux documents DGI non datés, d'abord rangés en 2012 et 2021, se sont révélés être des
   éditions 2025 et 2024 : déplacés en `cote_ivoire-2025-02` et `cote_ivoire-2024-04` (fichier,
   `chemin`, clé FTS et `provenance.csv` mis à jour).
3. Ligne `absent` 2022-03 (DGI présentation 2022, 404) supprimée du cache.
4. `fne.dgi.gouv.ci` a une chaîne de certificats incomplète : sondage et téléchargement 2026 faits
   via l'API Python avec `Config(verify_tls=False)` (la CLI n'expose pas l'option).

`socle-corpus verifier` sur une copie de `sources/citations-jo.yml` : 7/11 citations retrouvées
mécaniquement ; les 4 autres (3 circulaires des Douanes, dépliant DGI) n'ont pas de numéro au
format « n° AAAA-N » que le moteur sait chercher : vérifiées à la main (pages + images).

## Vérification des dispositifs (détail : `sources/citations-jo.yml`)

| Dispositif | Affirmation | Verdict | Texte, page du PDF |
|---|---|---|---|
| ITS | barème mensuel 0/16/21/24/28/32 % (seuils 75 000, 240 000, 800 000, 2,4 M, 8 M) | confirmé (vérifié sur l'image) | note DGI n° 00026 du 3-1-2024, p. 2 ; DGI Impôts et taxes 2025, p. 16-17 |
| ITS | fusion IS + CN + IGR ; abattement de 20 % supprimé | confirmé | note 00026, p. 1 ; AF 2025 art. 16, p. 78 |
| ITS | « fraction mensuelle exonérée portée de 300 000 à 320 000 » | **corrigé** : fraction exonérée des **pensions et rentes viagères** | note 00026, p. 1 et 3 |
| ITS | RICF 0 à 44 000 F/mois (1 à 5 parts) ; −75 % pour les retraités de plus de 70 ans | ajouté | note 00026, p. 2-3 |
| ITS | CN instituée par la loi n° 62-61 du 16-2-1962 | ajouté (lignée) | AF 2023 art. 13, p. 36 |
| ITS | dockers 1,5 % (art. 120 bis), contribution employeurs revue | nouvelle étape 2025 | AF 2025 art. 16, p. 78-79 |
| ITS | déclaration unique impôts/cotisations | confirmé | AF 2024 art. 5, p. 31 |
| TVA | taux normal 18 %, réduit 9 % | confirmé (9 % antérieur à 2012) | AF 2012 art. 2, p. 34 (OCR, vérifié sur l'image) ; DGI Impôts et taxes 2025, p. 48-49 |
| TVA | 20 % → 18 % par la LF 2003 | **rétrogradé `annonce`** (aucun texte national consulté) | — |
| TVA | « viande de luxe » au taux réduit | précisé | AF 2025 art. 1-4°, p. 48 |
| TVA | 2026 : suppression d'exonérations (art. 6), 9 % par ord. 2026-03, effet 17-1-2026 | confirmé | AF 2026 art. 6, p. 51 ; communiqué DGI, p. 1 |
| Douane | TEC CEDEAO au 1-1-2015, DD 0/5/10/20/35 % | confirmé | circ. 1687 du 29-12-2014, p. 1-2 |
| Douane | PCS 0,8 % et PUA 0,2 % dès 2015 | **corrigé** : en 2015 PCS 1 % (transitoire, hors UEMOA) ; RS 1 %, PCC 0,5 %, PCS 0,8 %, PUA 0,2 % attestés par circ. 1883 (SH 2017, 1-1-2018) et 2258 (SH 2022, 8-8-2023) | circ. 1687 p. 2 ; circ. 1883 p. 2 ; circ. 2258 p. 1-2 |
| Douane | TEC UEMOA 2000 | reste `annonce` | aucune circulaire ivoirienne retrouvée |

Sécurité sociale (pas de dispositif) : CNPS — vieillesse 14 % (55 % employeur / 45 % salarié,
soit 7,7 / 6,3 %), prestations familiales 5 %, maternité 0,75 %, AT/MP 2 à 5 % (guide employeur,
p. 12) ; au 1-1-2023, plancher 75 000, plafond retraite 3 375 000, plafond autres branches
75 000 F/mois, SMIG porté de 60 000 à 75 000 F par le décret n° 2022-986 (communiqué CNPS). Le
décret fixant les taux n'est pas en accès libre.

## Reports (versés au backlog)

- **Chapitres qmd non touchés** (consigne) ; à corriger après relecture :
  `site/fr/fiscalite/_impot_revenu.qmd` l. 126 (320 000 = pensions, pas « les plus bas
  salaires ») ; `_impots_indirects.qmd` l. 154-172 (PCS 1 % en 2015, 0,8 % + PUA attestés à partir
  de la circulaire 1883) ; citer de préférence la note DGI 00026 et les circulaires plutôt que des
  sources tierces (@deloitte2024ci). La golden (`golden/contenu.json`) changera au prochain rendu
  (chronologies modifiées).
- Trous : AF 2013-2016 et 2021 (non publiées en libre accès : les LF 2012-2015 et 2021 de la DGBF
  sont des budgets sans annexe fiscale — aucune mention du CGI dans leur couche texte ; LF 2021
  vérifiée sur l'image), ordonnance 2023-719, LF 2003, CGI antérieurs à 2024,
  décrets de taux CNPS, circulaire TEC UEMOA (2000).
- OCR complet non fait : loi 99-477 (Code de prévoyance sociale), ordonnance 2019-636, CGRAE
  2012 — à lancer si un dispositif « sécurité sociale » est ouvert.
- `socle.corpus` : la CLI n'expose pas `verify_tls` ; `verifier` ne reconnaît que les numéros
  « n° AAAA-N » (pas les circulaires « n° 1687 ») ; un texte à couche texte non décodable est
  indexé comme sain (critère : > 100 caractères) — un test de « lisibilité » éviterait le
  forçage manuel.
