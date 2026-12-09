# Backlog — repères socio-fiscaux de l'Égypte

Ébauche créée le 2026-12-08 (session sources-mena, 18e). Les TODO de chaque page
(`<!-- TODO … -->`) sont repris ici.

## Publication
- [x] 2026-12-08 : dépôt GitHub public `benjello/reperes-socio-fiscaux-egypte`, commit 1b37b0c,
      Pages « workflow », clé « CI repère Égypte (lecture) » (id 172491428) sur `socle-socio-fiscal`,
      secret `SOCLE_DEPLOY_KEY` ; action verte, https://benjello.github.io/reperes-socio-fiscaux-egypte/
      (6 pages en 200). Contrôle : les 110 montants de `scripts/budget_realise.py` sont au registre.
- [x] 2026-12-08 : glossaire (`glossaire.yml`, 6 entrées, annexe `_glossaire.qmd`, infobulles) :
      exercice budgétaire, compte définitif, exposé financier, chapitre 4, Takāful et Karāma,
      pension de sécurité sociale ; liens `#g-…` à la première occurrence dans les pages.
- [x] 2026-12-08 : **site passé en anglais, comme le guide jordanien** (demande de Mahdi, session
      diffusion ; non commité, relecture humaine d'abord). Titre « Egypt Tax-Benefit Guide » (calqué
      sur « Jordan Tax-Benefit Guide ») ; `_quarto.yml` : `lang: en`, Table/table/chapter,
      `csl: precis-en.csl` (copie locale du guide jordanien, locale en-GB) ; 6 pages traduites, noms
      de fichiers et ancres `#g-…` inchangés ; nombres à l'anglaise (1,234.5) dans le texte et les
      tableaux (`series_eg.fmt`, `to_markdown(disable_numparse=True)`) ; libellés de `series_eg.py`
      et notices de `scripts/references.py` en anglais ; `glossaire.yml` : blocs `en:` (fr gardés) ;
      rendu `socle-rendre --lang en` (AGENTS, README, `.github/workflows/pages.yml`). Contrôle :
      cellules des tableaux et nombres du texte identiques avant/après (normalisation des formats).
- [ ] À remonter au socle (traduction anglaise) : `glossaire.rendre_qmd` écrit en dur « Glossaire »,
      « Synonymes : », « Voir aussi : » (restent en français dans l'annexe) ; `precis-en.csl` et `en`
      dans `CSL_PAR_LANGUE` (socle-rendre écrit encore `site/precis.csl`, inutilisé) ;
      `socle-check-jargon` n'a aucun motif anglais (contrôle vide en `--langue en`) ;
      `socle-verifier-liens` plante sur un `references.json` en liste (`'list' object has no
      attribute 'get'`).
- [ ] Relecture humaine de la traduction : termes à valider — *final account law* (loi de
      règlement), *financial statement* (البيان المالي), *ration goods*, *National Organization for
      Social Insurance*, *Prime Minister's decision* (رئيس مجلس الوزراء), *Waqā'i' Miṣriyya* laissé
      en translittération ; dates des tableaux en jour/mois/année (signalé en légende).
- [ ] Glossaire, suite : lier les termes dans `comment-constitue.qmd` et `textes.qmd` ; ajouter les
      termes fiscaux quand le chapitre des impôts sera écrit (IR, TVA, cotisations).
- [ ] Ancres de registre `#r-…` pour les dates de réforme (règle 18a), lignée
      `dispositifs/takaful-karama.yml` (socle.dispositif).

## Budget (budget.qmd)
- [x] 2026-12-08 : IPC urbain de CAPMAS en moyenne d'exercice, vérifié (registre sources-mena,
      entrée « CAPMAS — bulletin mensuel de l'IPC ») → `data/series/ipc-urbain-exercice.csv`
      (indices 2015/16-2024/25, base 2018/19 = 100 ; taux seuls 2011/12-2014/15).
- [x] 2026-12-08 : EGP constants de 2024/25 (valeurs calculées, signalées) : `series_eg.ipc()` /
      `en_constants()`, tableaux `tbl-budget-constants` (2015/16-2024/25, indices publiés) et
      `tbl-chapitre4-constants` (2011/12-2014/15 rétropolés par chaînage des taux d'exercice
      publiés, marqués « (a) » ; contrôle : le chaînage reproduit les indices publiés à 0,15 pt) ;
      références `capmas-ipc-2019-12`, `-2020-07`, `-2025-12`.
- [ ] Remplacer le chaînage 2011/12-2014/15 par les indices d'exercice d'un bulletin en base
      janvier 2010 (bulletins 2015-2019, catalogue metadata.capmas.gov.eg) s'ils sont publiés.
- [x] 2026-12-08 : part du PIB (valeurs calculées) : PIB aux prix du marché de l'annuaire
      statistique CAPMAS (2024, tab. 17-2 ; 2021, tab. 18-2 pour 2011/12), vérifié (registre
      sources-mena, entrée « CAPMAS — annuaire statistique ») → `data/series/pib-prix-marche.csv`,
      `series_eg.pib()` / `en_part_du_pib()`, tableaux `tbl-budget-pib` (2015/16-2022/23) et
      `tbl-chapitre4-pib` (2011/12-2022/23) ; références `capmas-annuaire-2021`, `-2024`.
- [x] 2026-12-08 : PIB 2023/24 (13 903) et 2024/25 (18 136,3), préliminaires, notes PIB T4 du
      MPED, tableau 3 → `pib-prix-marche.csv` ; `tbl-budget-pib` et `tbl-chapitre4-pib` étendus à
      2024/25 ; références `mped-pib-2023-24`, `-2024-25` ; registre sources-mena, entrée « MPED —
      notes trimestrielles du PIB ».
- [ ] PIB : remplacer les valeurs préliminaires 2023/24-2024/25 quand une version révisée paraîtra
      (annuaire CAPMAS 2025, notes MPED suivantes). Révision de 2016/17-2019/20 (+5 % entre
      annuaires 2021 et 2024) non expliquée ; raccord 2015/16-2016/17 douteux.
- [ ] Sourcer l'origine des « autres recettes » de 2023/24 (902,8 Md) et la hausse des intérêts.
- [ ] Réalisé 2008/09-2014/15 (البيان المالي 2012/13-2014/15, Wayback Machine) ; loi de
      règlement 2022/23 (introuvable) ; ventilation des recettes fiscales par impôt.

## Subventions (subventions.qmd)
- [x] 2026-12-08 : ruptures datées dans la page : mécanisme d'indexation des carburants (avril 2019,
      البيان المالي 2019/20 p. 29) ; loi 148/2019 art. 111 lu sur fac-similé (JO n° 33 مكرر (أ) du
      19/8/2019, p. 66) : 160,5 Md EGP par an, +5,7 % composé, 50 ans (la traduction Andersen dit
      6 % : erreur). Section « En part du PIB » ajoutée.
- [x] 2026-12-08 : prix des carburants lus sur fac-similé du JO : décisions 1160/2014, 1435/2017,
      1130/2018 → tableau `tbl-carburants` (subventions.qmd) ; 2764/2018 (n° 52 مكرر (أ) du
      30/12/2018) : mécanisme pour l'essence 95 « à partir de la fin de décembre 2018 » (l'exposé
      financier dit avril 2019 = première révision) ; références `dec1160-2014`, `dec1435-2017`,
      `dec1130-2018`, `dec2764-2018` ; registre sources-mena, entrée « Carburants — décisions de
      prix du Premier ministre ».
- [ ] Fac-similés de 2807/2016 (n° 44 مكرر du 4/11/2016) et 1552/2019 (prix du 5/7/2019, n° 27
      تابع du 4/7/2019), 1553/2019 (butane) : lus en transcription laweg.net seulement (prix au
      registre, non publiés) ; 1558/2019 (extension du mécanisme) : reproduction mohamah.net
      douteuse ; hausses postérieures à 2019 (comité de tarification) non relevées.
- [x] 2026-12-08 : `tbl-carburants` prolongé à 2026 : décisions du ministre du Pétrole lues sur
      fac-similé des Waqa'i (dépôt SIS) 315/2023, 282/2024, 1595/2024, 1760/2024, 244/2026 ;
      communiqués du comité du 13/7/2022 et du 1/3/2023 ; 7 références (`decp*`, `mop-comite-*`) ;
      texte « Carburants, 2014-2026 » ; registre sources-mena.
- [x] 2026-12-09 : `tbl-carburants` complété d'après les communiqués du ministère du Pétrole
      (5/7/2019, 10/4/2020, 23/7/2021, 8/10/2021, 4/2/2022, 15/4/2022, 3/11/2023, 11/4/2025,
      17/10/2025) et la chronologie « ذاكرة البترول » (baisse d'octobre 2019) ; 10 références
      `mop-*` ; texte « Fuels, 2014-2026 » ; registre sources-mena.
- [ ] Carburants, suite : décisions 505/2019, 139, 339 et 581/2022, 140 et 1269/2023, 166 et
      2047/2025 (visas de 1760/2024 et 244/2026 ; absentes du dépôt SIS) : fac-similés à ouvrir au
      navigateur (aussi 2807/2016, 1552/2019, 1558/2019) ; 1595/2024 : le JO imprime « صدر فى 2023/7/24 » (coquille).
- [x] 2026-12-08 : électricité : rupture « Électricité, 2014-2024 » et tableau `tbl-electricite`
      (grilles domestiques 2014/15-2021/22 lues sur fac-similés diffusés par EgyptERA : décret PM
      1257/2014 « graduelle sur cinq ans », 2259/2015, décision du 8/8/2016, 312/2017, 157/2018,
      111/2019, 100/2020 ; report 207/2023 ; grilles de janvier et août 2024 d'après les pages
      EgyptERA) ; loi 87/2015 (n° 27 مكرر (ج) du 8/7/2015) ; 10 références ; registre
      sources-mena, entrée « Électricité — tarifs de vente résidentiels ».
- [x] 2026-12-09 : décision du 8/8/2016 = n° 436/2016 (catalogue DSpace de la Middle East
      Library for Economic Services, item d4338944… ; métadonnées, fichier réservé aux abonnés) ;
      table `tbl-electricite` et référence `decelec-2016` complétées. Grille d'août 2024 : sans
      doute la décision 217/2024 (sommaire des Waqa'i n° 194 du 4/9/2024, catalogue MELES ; texte
      non lu, à confirmer). Janvier 2024 et 2026 : rien d'électrique au sommaire des Waqa'i
      correspondantes (n° 17 du 21/1/2024, n° 168 du 4/8/2026) — non trouvé, pas « absent ».
- [ ] Électricité, suite : numéros des décisions de janvier 2024, août 2024, avril et août 2026
      (introuvables sur EgyptERA le 2026-12-08 ; absentes aussi des Waqa'i de 2024 indexées par le
      dépôt SIS mediadr.sis.gov.eg, fouillé le 2026-12-08 ; communiqués officiels du 17/8/2023, du
      4/4/2026 et du 2/8/2026 capturés et cités dans la page le 2026-12-08 : `cm-electricite-2023-08`,
      `moere-2026-04`, `moere-2026-08`) ; fac-similés de 160/2022 (Waqa'i n° 168 du 4/8/2022) et 8/2023 (Waqa'i du
      24/1/2023), connus par la presse seulement ; grilles 2026 (presse) non publiées ; dates d'effet
      2017/18-2019/20 (articles à relire) ; art. 4 de la loi 87/2015 (lu par OCR) ; grilles
      commerciales et industrielles non reprises.
- [ ] Décomposition de la ligne « contributions aux caisses de retraite » vs versement de
      l'art. 111.
- [x] 2026-12-08 : EGP constants (voir Budget).

## Takāful et Karāma (takaful-karama.qmd)
- [x] 2026-12-08 : décision 540/2015 lue sur fac-similé (الجريدة الرسمية n° 10 مكرر (د) du
      11/3/2015, et non الوقائع المصرية) : montants 2015 confirmés, page et référence corrigées.
- [ ] Revalorisations 2016-2024 : textes non lus ; modification d'août 2023 (Takāful 406,25,
      Karāma 562,50 EGP) annoncée par la presse, numéro à relever ; pistes : moss.gov.eg, laweg.net.
- [ ] Règlement d'application de la loi 12/2025 (décision 522/2026, n° 138 تابع (ب) du 28/6/2026),
      décret des montants (art. 14), base juridique de la hausse d'avril 2025 ; sens de
      « أيهما أصغر ».
- [ ] Ligne Takāful-Karāma propre dans le budget (compte définitif détaillé, budget-programme) ;
      écarts versements CAPMAS / transferts audités (0,5 à 2,6 Md).
- [ ] Colonnes CAPMAS 2016/17-2018/19 : exercice présumé (bulletins 2017-2019 à relire).

## Impôts et cotisations (textes.qmd)
- [ ] Barème IR (art. 8 loi 91/2005, chaque rédaction, Gazette), TVA, cotisations de la loi
      148/2019 ; lois 7/2024 et 8/2024 à lire (manshurat.org refusé au script).

## Corrections faites en route
- 2026-12-08 : registre sources-mena, loi 12/2021 (2019/20) — l'« écart de 10 000 EGP » entre
  la somme des chapitres et le total des dépenses était une erreur d'addition (somme exacte).
