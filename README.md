# reperes-socio-fiscaux-cote-ivoire

Repères socio-fiscaux de la **Côte d'Ivoire** : registre des sources, fiscalité (impôt sur le
revenu), Journal officiel. Bâti sur le cœur réutilisable
[`socle-socio-fiscal`](https://github.com/benjello/socle-socio-fiscal) — ce dépôt ne contient que le
spécifique ivoirien.

Ce dépôt est né pour **éprouver le socle sur un pays neuf** : il importe le cœur générique sans le
modifier et monte une première page (l'impôt sur le revenu).

## Contenu

| Élément | Rôle |
|---|---|
| `dispositifs/impot-revenu.yml` | lignée datée de l'IR/ITS, validée par `socle.dispositif` |
| `glossaire.yml` | notions FR, validées et rendues par `socle.glossaire` |
| `site/` | volume Quarto (page IR, glossaire, « comment constitué ») |

## Installation

```bash
uv sync            # tire le cœur socle-socio-fiscal (dépôt privé, via git SSH)
```

## Build du site

```bash
uv run socle-rendre --racine . --site site
```

## Modèle OpenFisca

Aucun modèle OpenFisca de la Côte d'Ivoire n'est disponible comme dépôt voisin à ce jour. Le barème
de l'impôt est donc tracé à partir des **textes de loi** (annexes fiscales), pas d'un modèle. Quand
un modèle existera, l'ajouter en dépendance de l'extra `site` (cf. `pyproject.toml`).

## Tests

```bash
uv run --extra dev pytest -q
```
