# reperes-socio-fiscaux-egypte

Repères socio-fiscaux de l'**Égypte** (ébauche) : budget de l'État réalisé (lois de règlement),
subventions, dons et prestations sociales (chapitre 4 du budget), transferts monétaires Takāful et
Karāma. Bâti sur le cœur [`socle-socio-fiscal`](https://github.com/benjello/socle-socio-fiscal) ;
les sources sont inventoriées et capturées dans le dépôt `sources-mena` (registre, corpus).

## Contenu

| Élément | Rôle |
|---|---|
| `site/` | volume Quarto (pages `.qmd`, `references.json`, `series_eg.py` pour lire les séries) |
| `data/series/` | instantanés versionnés des séries (le rendu ne lit jamais la source vive) |
| `scripts/budget_realise.py` | grandes masses réalisées, sommes contrôlées → `data/series/budget-realise.csv` |
| `scripts/references.py` | écrit `site/references.json` |
| `docs/notes/backlog.md` | reports et lacunes |

Provenance des séries (produites dans `sources-mena`) :

- `chapitre4-realise.csv` ← `sources-mena/sources/series/egypte-chapitre4-realise.csv`
  (`scripts/egypte_chapitre4.py`, البيان المالي 2015/16-2026/27) ;
- `solidarite-versements.csv` ← `egypte-mss-versements-capmas.csv` (bulletins CAPMAS) ;
- `takaful-karama-transferts.csv` ← `egypte-takaful-karama-transferts.csv` (états audités P145699) ;
- `budget-realise.csv` ← `scripts/budget_realise.py` (valeurs du registre de `sources-mena`, entrée
  « Ministère des Finances — budgets »).

## Rendu

```bash
uv sync --extra site
uv run python scripts/budget_realise.py   # si les valeurs changent
uv run socle-rendre --racine . --site site --lang en   # site en anglais (glossaire : blocs en:)
```

Déploiement : GitHub Pages par `.github/workflows/pages.yml` (`socle-deployer`), cache `_freeze`
versionné ; secret `SOCLE_DEPLOY_KEY` (clé de lecture du socle).
