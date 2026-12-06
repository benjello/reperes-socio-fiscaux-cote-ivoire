# Sourçage : tabacs 36 % (2018), vente d'immeubles 6 %/4 %, crédit-bailleur 2 % (2026-12-06)

Report de l'étape 4 du plan du helper de section (socle `docs/notes/plan-helper-section-dispositif.md`).
Recherche juriste en lecture seule ; **rien n'est saisi** : le rattachement `etapes: {date: id#n}` dépend
du socle non commité (étape 5 du plan, autre session). **Aucune page de JO lue** pour ces textes :
références relevées aux index (CNDJ, abidjan.net, codinorm) et dans les annexes fiscales.

Dates d'effet « calculées » : décret n° 61-175, trois jours francs après parution au JO, lecture de la
note DGI n° 4359 du 29-12-2017 (p. 3, https://budget.gouv.ci/doc/loi/ANNEXE%20FISCALE%202018.pdf).

## 1. Tabacs (`dispositifs/droits-accises.yml`, paramètre `tabacs`, étape `tabacs-2018`)

- **38 % au 2018-01-02** (pas 01-01) : annexe fiscale, loi n° 2017-870, art. 9 ; JO n° 7 spécial du
  29-12-2017 ; entrée en vigueur au 2 janvier 2018 selon la note DGI. Annexe lue.
- **36 %** : ordonnance n° 2018-145 du 14-2-2018, art. 2-3° (« 38 % » → « 36 % » à l'art. 9 de
  l'annexe). Taux confirmé par l'annexe fiscale 2019, art. 10, exposé des motifs (p. 38, lu).
  Texte de l'ordonnance : seulement une transcription non officielle (loidici.biz). JO **non trouvé**
  (pas au JO n° 30 du 12-4-2018 ; essayés : sgg.gouv.ci, FAOLEX, CNDJ, abidjan.net). Pas de clause
  d'effet ; annonce du Premier ministre le 15-2-2018 (CGECI). Retenu **2018-02-15**, `annonce`
  (non-rétroactivité sans clause expresse ; alternative 2018-01-02).
- **37 % au 2019-01-01** : annexe fiscale 2019, art. 10 (« 36 % → 37 % »), confirmé.

Saisie proposée (`#2` = 2e texte de `tabacs-2018`, l'annexe 2019 — à vérifier au moment de saisir) :

```yaml
valeurs: {"2015-01-01": 0.35, "2018-01-02": 0.38, "2018-02-15": 0.36, "2019-01-01": 0.37, …}
etapes:  {"2015-01-01": tabacs-2015, "2018-01-02": tabacs-2018, "2018-02-15": tabacs-2018#2, …}
```
et `date_effet` de `tabacs-2018` → `2018-01-02`.

## 2. Vente d'immeubles (art. 760-1° du CGI, paramètre `vente_immeubles`)

Baisses par **ordonnances**, pas par les annexes fiscales 2014-2015. JO identifiés, non lus (CNDJ payant).

| Taux | Texte | JO | Effet calculé | Niveau |
|---|---|---|---|---|
| 7 % | ord. 2013-280 du 24-4-2013, art. 1er | n° 03 spécial du 15-5-2013, p. 29 | 2013-05-19 | JO identifié + CGI |
| 6 % | ord. 2014-163 du 2-4-2014, art. 1er (ratifiée loi 2014-860) | n° 4 spécial du 18-4-2014 | 2014-04-22 | transcription notariale + CGI |
| 4 % | ord. 2015-206 du 24-3-2015 (ratifiée loi 2015-500) | n° 05 spécial du 10-4-2015, p. 64 | 2015-04-14 | déduit (CGI + annexe 2019, art. 4, p. 30) |

**La date 2020-01-01 saisie pour 4 % est erronée** (4 % depuis avril 2015). Valeurs proposées :
`{"2011-12-31": 0.10, "2013-05-19": 0.07, "2014-04-22": 0.06, "2015-04-14": 0.04}` (garder 2013-04-24
seulement si la date de signature est la convention du dépôt). Deux étapes à créer, `mutation-2014`
et `mutation-2015` (statut `annonce`, textes : l'ordonnance + annexe fiscale 2019 art. 4, exposé des
motifs « 10 % à 7 %, puis à 6 % et enfin à 4 % »,
https://tresor.gouv.ci/tres/wp-content/uploads/2019/01/Annexe_fiscale_2019-1.pdf).

## 3. Crédit-bailleur 2 % (paramètre `credit_bailleur`)

CGI 2026 (note sous l'art. 760-3°) : « réduit de moitié » par l'ordonnance n° 2015-771 du 9-12-2015,
art. 3 (ratifiée loi 2016-466, JO n° 11 spécial du 16-8-2016, p. 94, selon codinorm.ci). JO de
l'ordonnance probablement n° 21 spécial du 31-12-2015, p. 382 (extrait d'index CNDJ, non vérifié) →
effet calculé 2016-01-04. **2 % depuis 2016, pas 2024.** Statut `annonce`.

## Lacunes

- JO de l'ordonnance 2018-145 introuvable.
- Lire les ordonnances 2013-280, 2015-206, 2015-771 (CNDJ payant) : vérifier l'absence de clause
  d'effet propre. Index CNDJ en panne pendant la recherche : à reprendre.
- Crédit-bailleur 2013-2015 : 5 % fixe ou moitié du droit commun (3,5 % puis 3 %) ? Non tranché.
- Hors périmètre : autres valeurs datées « 2018-01-01 » (boissons 17 % et 14 % dès le 15-2-2018 par la
  même ordonnance) et autres dates d'effet 2018.
