# Dépouillement retraites (CNPS / CGRAE) et droits d'accises — 2026-12-03

Méthode : `socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md` et
`sources-citations-datation.md`. Corpus de textes gratuits (`~/projets/jo-cote-ivoire`, manifeste
`sources/textes-officiels.yml`). Livrables : `dispositifs/retraites.yml` (7 étapes),
`dispositifs/droits-accises.yml` (21 étapes), 17 citations nouvelles dans `sources/citations-jo.yml`
(toutes `verifie`, page du PDF) et un bloc de commentaire listant les sources HTML.

## 1. Passe hors ligne

- **Retraites** : loi 99-477 (OCR, p. 14-15 = JO p. 718-719), copie ressaisie de l'ordonnance 2012-03,
  communiqué du Conseil des ministres du 11-1-2012, guide de l'assuré social CNPS (p. 21-27, 40-43),
  ordonnance 2012-303 (p. 1-4) et décret 2012-365 (p. 2-3, 7, 10), par grep sur `ocr/*.txt` et
  `pdftotext` page à page.
- **Accises** : recherche par page (`accise|tabac|boisson|pétrolier|article 41x/42x`) dans toutes les
  annexes fiscales, lois de finances et brochures DGI. Les LFI 2013-2015 n'ont que des lignes de
  recettes (pas de taux) ; l'annexe 2017 ne touche pas aux accises.
- **Découverte** : la couche texte de l'annexe fiscale 2018 (`2017/11-ANNEXE-FISCALE-2018.pdf`) et de
  l'annexe 2017 est encodée avec un décalage de police (`&+$5*(` pour « CHARGE ») : la recherche plein
  texte (FTS) n'y trouve rien. Décodage par décalage de +29 sur les codes (script ad hoc, non versé), puis
  vérification sur l'image. L'annexe 2018 est essentielle (boissons, tabacs 38 %, institution des
  accises sur marbres/véhicules/cosmétiques).
- **Vérifications visuelles** (pdftoppm, 80-300 dpi) : loi 99-477 p. 14-15 ; ordonnance 2012-303 p. 3 ;
  décret 2012-365 p. 2, 3, 7, 10 ; décret 2012-652 p. 2 ; AF 2018 p. 8, 42, 45, 115, 116.
- **Erreurs d'OCR rattrapées** : loi 99-477 art. 150, l'OCR lit « 40 6% », l'image porte **50 %** ;
  décret 2012-365, l'OCR désaligne les numéros d'articles (les dispositions militaires sont aux art.
  27-31, non 31 seul).
- **Coquille du texte** : la loi 99-477 dit « montant **minimum** de la pension … 50 % du salaire moyen
  d'activité » ; l'ordonnance 2012-03 dit « maximum ». Reproduit tel quel, signalé.

## 2. Passe web (sites nationaux, ≥ 3 s entre requêtes)

| Source | Usage | Résultat |
|---|---|---|
| `dgi.cgici.com/V2026/page-113, 114, 116, 124, 250, 284.html` | CGI art. 403-408, 418-419, 1085, 1133 (texte en vigueur + versions 2022-2024, notes d'historique) | consulté, cité par URL |
| `web.sgg.gouv.ci/…/1373646924Decret N_2012-652.pdf` | limite d'âge 60/65 ans | ajouté au manifeste (clé 2012-06), téléchargé, OCR |
| `cnps.ci/…/ASSURANCE-VIEILLESSE-V2.pdf` | fiche retraite 2022 | ajouté (clé 2022-05), indexé |
| `presidence.ci` communiqués CM 1-10-2025 et 23-9-2026 | réforme CNPS 2025, ordonnances 2026 | HTML, `annonce` |
| `fonctionpublique.gouv.ci` (page 223) | limite d'âge 57 → 60, 60 → 65 | HTML, `annonce` |
| `cgrae.ci` | pages pension | **bloqué** (HTTP 503 pare-feu ; chaîne TLS incomplète) |
| `budget.gouv.ci/doc/loi/ANNEXE FISCALE 2015/2016/2021.pdf` | annexes manquantes | 404 ; absentes aussi de la page DGBF |

Commandes : `socle-corpus sonder --de 2012 --a 2012` puis `--de 2022 --a 2022`, `telecharger --liste`
(`2012 6`, `2022 5`), `indexer`, `ocr --liste` (`2012 6`). Aucun PDF modifié. Les sites de presse
(AIP, KOACI, linfodrome…) et les blogs (africapaierh, loidici) ont servi au seul repérage.

## 3. Lignées obtenues

### CNPS (salariés du privé)

| Période | Âge | Durée min. | Base | Annuité | Plafond | Pension minimum |
|---|---|---|---|---|---|---|
| 1999-2011 | 55 (anticipé 50) | 15 ans | 10 meilleures années | 1,33 % (av. 2000) / 1,7 % | « 50 % » (dit « minimum ») | ≥ 50 % du SMIG, montant non établi |
| 2012-2016 transition | 56 → 60 | 15 ans | 11 → 15 meilleures | 1,33 / 1,7 % | 50 % | arrêté biennal |
| 2016-sept. 2025 | 60 (anticipé 55, -5 %/an) | 15 ans | 15 meilleures | 1,33 / 1,7 % | 50 % | 30 000 F (`annonce`) |
| oct. 2025- | 60 | 15 ans | 15 meilleures | 2 % (15 premières années) puis 1,7 % | 100 % | 60 000 F (`annonce`) |

Bonification enfants : 10 % par enfant (30 % max), jusqu'à 16 ans puis 21 ans depuis 2012. Réversion :
50 % ; orphelins 20 % chacun (père ET mère jusqu'en 2025 ; père OU mère ensuite, `annonce`).

### CGRAE (agents de l'État, depuis le 1-1-2012)

1,75 % des émoluments de base (moyenne des traitements indiciaires des 5 dernières années) par annuité,
40 annuités max (70 %) ; minimum ≥ 50 % du SMIG ; pension sans condition d'âge après 15 ans de services
(jouissance à la limite d'âge, anticipation ≤ 5 ans à -5 %/an) ; limite d'âge 60 ans (D à A3) / 65 ans
(A4 à A7) au lieu de 57 / 60 ; femmes : -1 an par enfant (3 max). Militaires : mêmes paramètres.
Ex-agents temporaires : 60 ans, 15 ans, 1,75 %, 30 annuités max. Avant 2012 : non établi.

### Droits d'accises

Tabacs (droits d'accises, art. 418-III) — taux global entre parenthèses (+ sport, + solidarité) :
types multiples (av. 2015) → 35 % (2015-2017) → 38 % (1-1-2018) → 36 % (ord. 2018-145, 14-2-2018) →
37 % (2019, 44 %) → 38 % (2020, 45 %) → 39 % (2021, 46 %) → 40 % (2022, 47 %, extension cigarette
électronique / chicha) → 41 % (2023, 48 %) → 42 % (2024, 49 %) → **57 % (2025 ; sport 7 %, solidarité
6 % : 70 %)**. Base minimale : 15 000 F (local et union douanière) / 20 000 F (hors union) les 1 000
cigarettes jusqu'en 2024 ; 20 000 F uniforme en 2025 ; 20 000 / 25 000 F en 2026.

Boissons (art. 418-I-II) : fin 2017 champagne 25, vins ord. 25, mousseux/AC 30, bières 15, autres < 35°
35, ≥ 35° 45, non alcoolisées 12 % ; 1-1-2018 : 40 / 35 / 40 / 25 / 40 / 45, non alcoolisées 20 % ;
depuis l'ord. 2018-145 : bières 17 %, non alcoolisées 14 %, le reste inchangé (situation 2026).

Produits pétroliers (TSU, art. 408, depuis l'ord. 2014-50) : super 85, essence 75, gas-oil 25, huiles
minérales 25 F/l ; DDO 45, fuels 10, graisses 20 F/kg ; carburéacteur, pétrole lampant exonérés.

Autres : eau 0 / 27 / 165 / 221 / 108 F/m³ ; cartouches 12 F ; marbres et véhicules ≥ 13 CV 10 %
(2018, abrogé en février 2018, rétabli en 2019) ; cosmétiques 10 % (2018, abrogé, rétabli en 2021),
hydroquinone 50 % (2021) puis 15 % (2022) ; timbre fiscal sur le tabac (2024, tarif par arrêté).

## 4. Divergences relevées

- **AF 2025, base minimale des cigarettes** : le PDF DGBF porte 40 000 F ; le CGI 2026 (art. 419, 1085)
  et l'annexe 2026 (p. 100) disent 20 000 F. Version codifiée retenue (le PDF DGBF serait le projet).
- **Taxe de solidarité** : la brochure DGI 2025 (p. 94) affiche 2 %, le CGI 2026 (art. 1133) 6 % depuis
  l'AF 2025 : brochure non mise à jour.
- **TSU** : la brochure « Le système fiscal ivoirien » 2024 (p. 54) donne 25-220 F/l, 50 F/kg, DDO 115 F,
  contredits par le CGI 2026 et la brochure 2025 : non retenus.

## 5. Restes (payants ou introuvables en libre accès)

- **JO (abonnés)** : Code de prévoyance sociale avant 1999 ; arrêtés de pension minimum CNPS (montants et
  dates avant 2025, dont l'instauration des 30 000 F) ; texte officiel de l'ordonnance 2012-03 ;
  ordonnance de 2026 modifiant la loi 99-477 (numéro, texte, date d'effet de la réforme de 2025) ;
  ordonnance 2025-407 (prime spéciale de retraite CGRAE) et sa modification ; textes CGRAE d'avant 2012
  (taux d'annuité, référence de calcul).
- **Fiscalité** : ordonnance 2018-145 du 14-2-2018 (texte et date d'effet ; seules les notes du CGI en
  témoignent) ; annexes fiscales 2015 (loi 2014-861), 2016 et 2021 (loi 2020-972) non publiées sur un
  site national ; annexes antérieures à 2015 (taux tabac par type, taux boissons avant 2018) ;
  ordonnances TSU 97-218, 2000-252, 2008-312, 2009-70 et 2014-50 (tarifs antérieurs, date d'effet).
- **Bloqué** : `cgrae.ci` (503) — à consulter à la main.
- **Non traité** : droits d'accises perçus au cordon douanier (DGD) au-delà de ce que dit le CGI ;
  arrêté de tarif du timbre fiscal sur le tabac ; prix minima de vente des cigarettes (arrêté
  interministériel 090 du 2-9-2024, cité par l'AF 2025 p. 85).
