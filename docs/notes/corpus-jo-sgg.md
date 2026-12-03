# Corpus JO depuis le SGG — sondage du 2026-12-03

Objectif : constituer un corpus de Journaux officiels de la République de Côte d'Ivoire (JORCI)
pour `socle-corpus` à partir du Secrétariat général du gouvernement (SGG).
**Conclusion : infaisable depuis le SGG.** Aucun `corpus.yml` ni connecteur n'a été écrit : il n'y
a rien à inventorier.

Politesse : ~20 requêtes au total, espacées de 3 s, User-Agent `socle-socio-fiscal/0.1`.
5 PDF téléchargés (identiques), puis supprimés.

## 1. Nouveau site `web.sgg.gouv.ci`

- Rubrique : <https://web.sgg.gouv.ci/journal-officiel> (lien du menu d'accueil).
- `robots.txt` : `User-agent: *` sans `Disallow` ; ni captcha ni blocage ; HTML servi côté
  serveur (jQuery). La « pagination » est **purement côté client** (script qui masque les
  `#pagination .item`) : tout le listing est dans la page. `?page=2` renvoie la même page ;
  `/journal-officiel/2` → 404 ; `/uploads/journal/` → 403 (pas d'index).
- Contenu : **5 entrées**, toutes intitulées « Journal Officiel - N°18 du Jeudi 02 Mai 2002 ».
- Schéma d'URL : `/uploads/journal/<horodatage Unix + suffixe aléatoire>.pdf`
  (ex. `17772994077.pdf`, horodatage 1777299407 = 2026-04-27) : **non déterministe**.
- Les 5 PDF ont **le même SHA-256** (`4aae0d44…7b7c`, 1 040 274 octets, 20 pages) : un seul
  fascicule téléversé cinq fois (essais de mise en ligne). C'est aussi le fichier
  `sources-afrique-ouest/corpus/cote_ivoire/ci-jo-recent-01.pdf` (même empreinte).
- Format : **scan** (Acrobat 4.0 Scan Plug-in, 2005 ; images CCITT 1 bit, 200 dpi) ;
  `pdftotext -l 2` → 2 caractères. Statut moteur : `scan_sans_texte`.
- Rubriques voisines (`/publications/Documents officiels`, `/publications/sous-categorie/1..5`) :
  textes individuels (lois, décrets, ordonnances, 2012-2013 surtout), aucun fascicule de JO.

Couverture réelle : **un seul numéro (n° 18 du 2 mai 2002)**. Cadence : aucune.

## 2. Ancien site `sgg.gouv.ci`

- Certificat TLS **expiré** (curl : `certificate has expired`) ; lisible seulement avec
  vérification TLS désactivée. `robots.txt` → 302 vers `secure.sndi.ci/Inconnue.xml`.
- `jo.php` : **formulaire d'identification** (`web.php?action=setcnx`, nom d'utilisateur / mot de
  passe) : le JO est réservé aux abonnés. Mention : « seule la version originale du Journal
  Officiel disponible dans ses locaux a valeur probante ».
- `documentheque.php` : « Mise à jour en cours… » ; `documentheque.php?id_cas=2` liste des
  « Textes majeurs » (textes isolés publiés en 2018, PDF sous `photo_doc/`), pas des fascicules ;
  `photo_doc/` → 302 vers `secure.sndi.ci/Interdit.xml`.

## 3. Volumétrie

Depuis le SGG : 1 fascicule (1 Mo). Le JORCI paraît pourtant à un rythme soutenu (n° 66 au
1er août 2024 d'après abidjan.net) : de l'ordre de 100 numéros par an, non diffusés en libre.

## Pistes (non suivies, à arbitrer par l'humain)

- **Abonnement SGG** (`sgg.gouv.ci/jo.php`) : seule source nationale complète repérée ; demande
  d'accès à formuler hors automate.
- **Copies isolées sur des sites ministériels** (nationales, mais éparses et non énumérables) :
  ex. `finances.gouv.ci/images/pdf/2016-21_attributions_des_membres_GOUV.pdf` (JO du 24 mars
  2016, 10,4 Mo), `famille.gouv.ci/uploads/publications/176960292475.pdf` (JO 64e année n° 7,
  1,6 Mo) — HEAD 200, non ouverts. Utilisables au cas par cas pour une citation précise
  (`telecharger --liste` ne s'applique pas : il faudrait un manifeste à URL explicites).
- **CNDJ** (cndj.ci, biblio.cndj.ci) : textes individuels avec référence JO, sous abonnement.
- Hors périmètre « sources nationales » : abidjan.net / MonKiosk (vente au numéro).
