# Consignes pour les agents

Repères socio-fiscaux de l'Égypte, sur le socle `socle-socio-fiscal`. Conventions du socle :
`../socle-socio-fiscal/docs/conventions/` (rédiger-un-chapitre-court, sources-citations-datation).

- **Toujours `uv run`**. Rendu : `uv run socle-rendre` (langue `en` lue dans `[rendu]` du `socle.toml`).
- **Site en anglais** (« Egypt Tax-Benefit Guide », comme `jordan-tax-benefit-guide`) : pages
  rédigées en anglais, nombres à l'anglaise (1,234.5), glossaire lu dans les blocs `en:` de
  `glossaire.yml`, style de citation local `site/precis-en.csl`. Noms de fichiers et ancres
  `#g-…` inchangés (liens publiés). Commentaires `<!-- TODO -->` en français.
- **Sources** : registre et corpus dans `../sources-mena` (`sources/registre.yml`, `corpus/egypte/`).
  Une valeur n'entre dans une page que si elle est `verifie` au registre ; un texte lu seulement
  sur reproduction est dit tel ; aucun barème publié sans la *Gazette*.
- **Séries** : instantanés dans `data/series/`, recopiés de `sources-mena/sources/series/` ; la
  cellule de page ne calcule rien d'autre que des regroupements et des parts (`site/series_eg.py`).
- **Publié** : ni nom de fichier interne, ni récit de recherche (`socle-check-jargon`), ni modèle
  OpenFisca (`socle-check-modele`) ; manques en `<!-- TODO (rôle) : … -->`.
- **Backlog** : `docs/notes/backlog.md`, tenu dans le même changement que les pages.
- **Ne committe pas** sans relecture humaine, sauf consigne explicite.
