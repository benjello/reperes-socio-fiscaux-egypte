# Plan — chapitres impôts et cotisations (remplacent `site/textes.qmd`)

Modèle : `../jordan-tax-benefit-guide/site/en/income-tax/_income_tax.qmd`. Conventions :
`../socle-socio-fiscal/docs/conventions/rediger-un-chapitre-court.md` (règle 16, plan type).
Faits : registre `../sources-mena/sources/registre.yml`, section egypte (entrées citées par chapitre).
Voie retenue : rédaction directe en `.qmd` (pas de plan YAML `socle.squelette`), tableaux écrits à la
main — trois chapitres courts, aucune série nouvelle.

Règle de publication : seule une valeur `verifie` entre dans la page. Les textes au statut
`reproduction` (IR loi 91/2005 d'origine, 7/2024 ; loi 8/2024 ; GST 11/1991) sont nommés,
leurs valeurs restent (30/2023 passé à `verifie` le 2026-12-10, publié) en `<!-- TODO -->` tant que la décision humaine (fac-similé ou mention
« read in a reproduction ») n'est pas prise. Le tableau 7/2024 est prêt, en commentaire, dans
`impot-revenu.qmd`.

## 1. `impot-revenu.qmd` — *Personal income tax* `{#sec-income-tax}`
Registre : « Impôt sur le revenu — loi 91/2005 » (`lignee_bareme`, `sans_effet_sur_bareme`).

- Encadré « Sources and dating ».
- Ouverture : loi 91/2005, art. 8 (barème) et 13/1 (exonération personnelle des salariés).
- Vue d'ensemble : tableau des ruptures (4 col.) — 2005 loi fondatrice ; 2017 loi 82/2017
  (réductions d'impôt selon la tranche) ; 2020 loi 26/2020 (barème par classes de revenu total).
  Trois points : taux supérieur 20 → 25 → 22,5 → 25 → 27,5 % ; tranche à taux zéro relevée ;
  les hauts revenus perdent les tranches basses. Rendement : renvoi au budget (TODO).
- Mécanique de calcul : revenu net, arrondi à la dizaine, tranches, formule $T(R)$, classes
  (taux de départ), exemple chiffré sur le barème 175/2023 (verifie).
- Réformes datées (une sous-section par rupture, étapes en tableau et chronologie repliée) :
  2011-2014 (51/2011, 101/2012 jamais appliqué, 11/2013, 44/2014 temporaire) ; 2015 (96/2015, TODO) ;
  2017-2018 (82/2017, 97/2018) ; 2020 (26/2020, tableau des classes) ; 2023 (30/2023 nommé,
  175/2023 barème) ; 2024 (7/2024 nommé, barème en TODO).
- État du droit : au 31 octobre 2023 (175/2023, dernier barème lu à la Gazette) + mention 7/2024.
- Dispositif secondaire : loi 151/2026 (hors barème ; lue sur reproduction, comme déjà publié).
- Rendement : TODO (quatrième dépouillement : exposés financiers, comptes définitifs).

## 2. `tva.qmd` — *Value added tax* `{#sec-vat}`
Registre : « TVA — loi 67/2016 » (`lignee`).

- Encadré ; ouverture : loi 67/2016 (en vigueur 8/9/2016), remplace l'impôt général sur les ventes
  (loi 11/1991, nommée seulement).
- Vue d'ensemble : une seule rupture → tableau « loi fondatrice et principales étapes »
  (67/2016 ; 3/2022 ; 177/2023 ; 157/2025 ; 149/2026). Points : 14 % depuis 2017/18 ; taux
  réduit 5 % ; « impôt du tableau » sur le tabac.
- Mécanique : taxe sur la valeur ajoutée, taux $t$, seuil d'enregistrement 500 000 EGP (art. 16),
  exonérations (57 postes), taux zéro export ; articles de déduction : TODO.
- Taux : 13 → 14 % (art. 3) ; 5 % (machines, construction jusqu'en 2025, appareils médicaux 2026).
- Le tableau : cigarettes 2016 / 2023 / 2025 (tableau), autres produits.
- État du droit au 29 juillet 2026.
- Rendement : TODO.

## 3. `cotisations.qmd` — *Social contributions* `{#sec-social-contributions}`
Registre : « Assurance sociale — loi 148/2019 » (`bornes_salaire_cotisation`), « Assurance santé
universelle — loi 2/2018 ».

- Encadré ; ouverture : loi 148/2019 (en vigueur 1/1/2020), règlement 2437/2021.
- Vue d'ensemble : deux ruptures — loi 2/2018 (assurance santé universelle, progressive par
  gouvernorat) et loi 148/2019 ; tableau ; points (21 % vieillesse, hausse d'un point tous les
  sept ans jusqu'à 26 % ; bornes revalorisées de 15 % par an ; versement du Trésor).
- Mécanique : salaire de cotisation borné, $C = \tau \min(\max(w, w_{min}), w_{max})$ ; bornes
  2020-2026 (tableau, source : règlement art. 53 puis communiqués de l'Autorité).
- Taux par risque (art. 19, 36, 46, 70, 86) ; autres catégories d'assurés.
- Assurance santé universelle (art. 40, tableaux 1-2) ; contribution « takafulia » ; tabac.
- Financement par le Trésor (art. 111) ; loi 8/2024 nommée.
- Rendement : TODO (comptes de l'Autorité, hors champ du volume).
