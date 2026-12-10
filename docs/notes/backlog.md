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
- [x] 2026-12-09 : langue de rendu au socle (choix : la langue décide, pas de couche régionale
      MENA, trop peu de fiscalité commune) : `precis-en.csl` empaquetée et `en` dans
      `CSL_PAR_LANGUE` ; `[rendu] langue = "en"` dans `socle.toml`, lu par `socle-rendre` ;
      `site/precis.csl` retiré ; `socle.chiffres_arabes` (٠-٩ → 0-9). Socle non commité : le
      `pyproject.toml` pointe vers `../socle-socio-fiscal` (path) — revenir au git après push.
- [ ] À remonter au socle (traduction anglaise) : `glossaire.rendre_qmd` écrit en dur « Glossaire »,
      « Synonymes : », « Voir aussi : » (restent en français dans l'annexe ; glossaire.py en cours
      de modification par une autre session le 2026-12-09) ;
      `socle-check-jargon` n'a aucun motif anglais (contrôle vide en `--langue en`) ;
      `socle-verifier-liens` plante sur un `references.json` en liste (`'list' object has no
      attribute 'get'`).
- [ ] Relecture humaine de la traduction : termes à valider — *final account law* (loi de
      règlement), *financial statement* (البيان المالي), *ration goods*, *National Organization for
      Social Insurance*, *Prime Minister's decision* (رئيس مجلس الوزراء), *Waqā'i' Miṣriyya* laissé
      en translittération ; dates des tableaux en jour/mois/année (signalé en légende).
- [x] 2026-12-10 : 6 termes fiscaux ajoutés (exonération personnelle, tranche à taux zéro,
      réduction d'impôt 2017-2020, classes de revenu total, tableau de TVA, salaire de cotisation ;
      12 entrées) ; liens posés sur « classes » (impot-revenu) et « contribution wage » (cotisations).
      Synonymes arabes seulement quand lus dans les pages.
- [x] 2026-12-12 : glossaire, suite — liens posés (comment-constitue : final account, financial
      statement, fiscal year ; tva « table » ; impot-revenu : personal exemption, zero-rate band, tax
      reduction). Synonymes arabes lus : إعفاء شخصي (art. 13/1, lois 30/2023 et 7/2024, couche
      texte) ; الشريحة الأولى « معفاة من الضريبة » et خصم من الضريبة المستحقة (loi 82/2017, JO 24
      مكرر (ج), p. 12, image). Les « classes » n'ont pas de nom dans 26/2020 (en-têtes de colonnes
      « صافى الدخل الذى يتجاوز … ») : pas de synonyme arabe.
- [x] 2026-12-11 ter : 3 termes des cotisations (pension complémentaire, assurance santé
      universelle, ticket modérateur ; 15 entrées), liés dans cotisations.qmd. Synonymes arabes :
      seulement ceux lus dans la page (pas de terme arabe relevé pour le ticket modérateur, tableau 3
      de 2/2018 à relire).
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

## Impôts et cotisations (impot-revenu.qmd, tva.qmd, cotisations.qmd)
- [x] 2026-12-09 : textes réunis et reportés au registre sources-mena (entrées « Impôt sur le
      revenu » avec `lignee_bareme` 2005-2024, « TVA » avec `lignee` 1991-2026, « Assurance
      sociale » avec `bornes_salaire_cotisation` 2020-2026, nouvelle « Assurance santé universelle
      — loi 2/2018 »).
- [x] 2026-12-10 : plan `docs/notes/impots-cotisations-plan.md` ; `textes.qmd` remplacé par trois
      chapitres anglais (*Personal income tax*, *Value added tax*, *Social contributions*) ;
      `scripts/references.py` : 21 références ajoutées (lois modificatives, règlement 2437/2021,
      loi 2/2018, communiqués NOSI) ; `socle-rendre` sans référence ni renvoi manquant ;
      `socle-check-jargon` et `socle-check-modele` propres. Index mis à jour.
- [x] 2026-12-10 : loi IR 30/2023 lue sur la version électronique officielle du JO (ETA,
      `jo-loi-30-2023-ir-ar.pdf`, filigrane « صورة إلكترونية ») : barème, classes, art. 13/1
      (15 000) confirmés p. 6-7 ; registre passé à `verifie` ; barème publié.
- [x] 2026-12-10 : **décision humaine** sur IR 7/2024, loi 8/2024, loi 151/2026 et barème
      d'origine de 91/2005 : **pas de publication sur reproduction**, on attend le fac-similé. Pages :
      existence et objet des lois seulement, sans valeur (taux de 151/2026 retirés).
- [x] 2026-12-10 : loi 151/2026 lue sur le PDF ETA (`jo-loi-151-2026-ir-ar.pdf`, JO n° 30 مكرر
      (أ) du 28/7/2026, p. 10-19, impression doPDF comme 149/2026 déjà `verifie`) et le rectificatif
      du 8/8/2026 (art. 42 et non 43 ; exercices 2023 et non 2022 ; art. 29 bis et non 39 bis) ;
      registre `verifie` ; § `sec-it-2026` publié (taux, forfaits, incitation de cotation) ;
      référence `loi151-2026` → JO.
- [x] 2026-12-10 : **décision humaine** (réponse à la question ci-dessous) : « le mieux est
      d'avoir une source officielle, mais on fait avec ce que l'on a et on le note ». Loi 7/2024
      publiée (`tbl-it-2024` : 0 % jusqu'à 40 000, 10 % -55 000, 15 % -70 000 ; classes inchangées ;
      exonération 20 000 au 1/3/2024), relue sur la couche texte ; loi 8/2024 : art. 112 publié —
      réexamen du versement du Trésor **tous les quinze ans au lieu de vingt** (le registre disait
      l'inverse ; texte de 2019 : « après trente ans », amendement intermédiaire non identifié).
      Mentions « copie ETA, pas d'image du JO » dans les pages et `references.json`. Liste des
      sources introuvables : `docs/notes/introuvables.md` (à tenir à jour).
- [x] ~~**Question humaine**~~ (tranchée le 2026-12-10, voir ci-dessus) : le PDF d'ETA pour 7/2024 est le même fichier que la copie manshurat
      (Wondershare, sans image ; idem investinegypt.gov.eg). 149/2026 et 151/2026 (doPDF, sans
      image, publiés par ETA) sont acceptés comme `verifie`. Accepter aussi la copie ETA de 7/2024
      (et la copie manshurat de 8/2024, même numéro 7 مكرر (أ)), ou exiger une image du JO ? Image
      du numéro complet : dspace.id.com.eg, handle 123456789/3772 (Amiriya), téléchargement soumis
      à compte (401) — à ouvrir à la main si l'humain a un accès.
- [ ] Fac-similés à trouver (publiés sur copie, voir `introuvables.md`) : IR 7/2024,
      8/2024 (barème d'origine de 91/2005 : trouvé le 2026-12-10, voir ci-dessous). Pistes : pages 20+
      de la liste des lois du MF, cc.gov.eg, laweg.net, numéro 7 مكرر (أ) de 2024 auprès d'Amiriya.
- [x] 2026-12-11 : rendement par impôt — série `data/series/impots-realise.csv` (instantané de
      sources-mena `egypte-impots-realise.csv`, script `egypte_impots.py`, registre « Égypte —
      recettes fiscales réalisées par impôt », `verifie`) : tableaux d'impôts du البيان المالي,
      éditions 2018/19-2026/27, réalisé 2014/15-2024/25 ; total = lois de règlement au million.
      Sections « Revenue » dans `impot-revenu.qmd` (fig. et tableau des impôts sur le revenu) et
      `tva.qmd` (TVA, tableau, douanes) ; `series_eg.impots_postes()` contrôle le total.
      `cotisations.qmd` : contribution du Trésor au chapitre 4 (réalisé) et décomposition de
      l'annuité de l'art. 111 publiée pour le projet 2026/27 (169 211 M au ch. 4 sur 254 232 M).
- [ ] Recettes de cotisations de la NOSI (comptes de l'Autorité, hors budget) et de l'assurance
      santé universelle : aucune source au corpus ; recherche web impossible le 2026-12-11
      (crédit Brave épuisé). Part de l'annuité art. 111 réglée en obligations, par exercice.
      2026-12-11 (DuckDuckGo) : comptes de la NOSI non publiés, seulement la presse (voir
      `introuvables.md`) ; rien de publiable.
- [x] Impôts : réalisé 2011/12-2013/14 (éditions 2015/16 et 2017/18 du البيان المالي) : fait le
      2026-12-10 (série sources-mena 1 539 obs., registre verifie) ; figures, tableaux et prose de
      impot-revenu.qmd et tva.qmd étendus à 2011/12-2024/25.
- [x] Impôts : tableau « الضرائب الأخرى » au détail, % du PIB et monnaie constante : fait le
      2026-12-10 — budget.qmd § sec-budget-taxes (tbl-taxes, tbl-taxes-constants, tbl-taxes-pib,
      tbl-other-taxes), series_eg.impots_grands / impots_autres.
- [ ] Impôts : TVA, douanes et autres impôts de l'édition 2025/26 (glyphes vectoriels, non lus —
      années couvertes par 2024/25 et 2026/27) ; lois de règlement 2011/12-2014/15 pour recouper
      les totaux (aujourd'hui recoupés par le tableau d'évolution de l'édition 2017/18).
- [ ] Socle : `socle-check-jargon` sans argument contrôle 0 fichier dans ce dépôt (passer
      `site/*.qmd`) — à corriger dans le socle.
- [ ] Monnaie constante (r. 8-9) : bornes de cotisation et montants fixes du tabac — il faut un
      indice des prix calendaire (l'instantané n'a que des moyennes d'exercice, jusqu'à 2024/25).
- [x] 2026-12-10 : IR — classes de la loi 175/2023 relevées sur l'image du JO (n° 43 مكرر (ج),
      p. 2-3, filigrane « صورة إلكترونية ») : 600-700 000 dès 10 % (-45 000), 700-800 000 dès 15 %,
      800-900 000 dès 20 %, 900 000-1 200 000 dès 22,5 % (en-tête imprimé « 1 000 000 », lu comme
      1 200 000 et signalé), > 1 200 000 : 25 % puis 27,5 % ; publié `tbl-it-2023-classes`.
      Loi 91/2005 lue en image (p. 10-13) : art. 6 (4 catégories), 9 (salaires), 11 (10 % hors
      employeur principal), 12 (pensions), 13/2-7 (cotisations, primes, avantages collectifs ;
      plafond 15 % ou 3 000 « أيهما أكبر ») ; publié dans § sec-it-calculation ; registre mis à jour.
- [x] 2026-12-13 : IR — art. 22-26 de 91/2005 lus en image (JO p. 17-19 = PDF p. 16-18) :
      conditions, charges déductibles et non déductibles, amortissement ; art. 22 point 2 réécrit
      par 30/2023 (JO p. 7 : factures électroniques 7/2023, reçus 1/2025). Publié dans
      impot-revenu.qmd § sec-it-calculation. Piège noté : 30/2023 p. 8 « مادة (33/ فقرة رابعة) »
      est l'art. 33 (professions, 15 % ou 10 000 EGP, le moindre), pas l'art. 13.
- [x] 2026-12-14 : IR — art. 27-46 et 49 de 91/2005 lus en image (JO p. 20-30) ; état 2019 lu
      dans la consolidation WIPO (texte recomposé, p. 19-26) ; 30/2023 p. 8 relue (art. 33 al. 4 :
      15 % ou 10 000 EGP, le moindre). Publié dans impot-revenu.qmd § sec-it-calculation
      (amortissement accéléré, créances, pertes, prix de pleine concurrence, exonérations art. 31,
      professions art. 32-36, foncier art. 37-45). Registre mis à jour.
- [ ] IR, reste : dernier alinéa de l'art. 13 après le décret-loi 53/2014 (texte à trouver) ;
      art. 24 point 6 (coûts de financement des revenus exonérés : version anglaise Andersen 2025,
      texte modificatif introuvable au corpus) ; texte de 2005 de l'art. 33 (JO p. 23 absente du
      scan ETA : essayer le scan nib.gov.eg ou le recueil ETA 2018) ; JO des lois 17/2015
      (art. 27), 53/2014 (art. 31, 33), 11/2013 (art. 36), 196/2008 et 158/2018 (art. 37-42), lues
      seulement dans la consolidation WIPO ; autres modifications des art. 23-30 ; art. 29 bis
      (pertes sur titres, abrogé en 2026) ; impôt des sociétés (art. 49 : 20 % en 2005 ; 40 % et
      40,55 % pour Canal, EGPC, BCE, pétrole) : page à créer ? ; population couverte.
- [x] TVA (2026-12-10) : art. 2, 22, 30, 36, 38 de 67/2016 lus sur image ; art. 22/30 modifiés par
      3/2022 et 149/2026 (crédit remboursé après quatre périodes) ; sections I (tableau seul) et II
      (tableau + TVA) du tableau ; note 3 des cigarettes de 157/2025 (12 %/an pendant trois ans dès
      le 5/11/2025) ; exonérations abrogées (52 en 2022, 18 et 48 en 2025), 58 ajoutée. Publié dans
      tva.qmd (§ calculation, table, state of law, chronologie).
- [x] 2026-12-12 : TVA — lois 208/2017 (JO n° 47 تابع du 23/11/2017) et 13/2020 (JO n° 8 مكرر (ب)
      du 24/2/2020) lues sur les fac-similés ETA (session) : cigarettes 350/550/650 piastres (bornes
      18 et 30 EGP) puis 400/650/700 (24 et 35) ; mu'assel 150 % (2016) → 175/150 → 200/165 ;
      tabac chauffé 1 400 EGP/kg et liquides 2 EGP/ml dès 2020 ; tabac brut minimum 16 → 20 → 30
      EGP/kg. Publié dans tva.qmd (étapes, `tbl-vat-cigarettes` à cinq colonnes, prose, chronologie).
- [x] 2026-12-15 : TVA — arrêté 417/2025 (scan signé ETA ; الوقائع المصرية n° 237 تابع (ج) du
      23/10/2025 d'après la notice dspace, fichier en 401) lu sur image : art. 1 (intrants
      indirects), 29 (taxe sur le stock à l'enregistrement), 34 bis/4 (lignes de production en
      envois partiels), 43 (services à caractère continu), 45 bis (alcools +15 %/an dès le
      1/1/2026, 12 % dès le 1/1/2029) ; loi 157/2025 art. 3 al. 2 (JO p. 5) relue. Publié dans
      tva.qmd (§ calculation, table, chronologie, état du droit : 3 220 / 4 140 / 5 520 EGP/hl
      calculés). Statut « verifie » de 417/2025 décidé par la session : **à confirmer par l'humain**.
      Rectificatif des lois 149-151/2026 relu : déjà intégré. Capturés au corpus : règlement
      66/2017 (ETA, 120 p., non lu), arrêté 450/2026 (fin des litiges fiscaux, loi 152/2026, hors
      champ pour l'instant).
- [ ] TVA, reste : bornes des cigarettes au 29/7/2026 (première hausse au 5/11/2025 ou 2026 ?
      arrêté du Conseil des ministres ?) ; texte des postes d'exonération réécrits (2022, 2025,
      2026) ; loi 3/2017 (art. 2 al. 2, JO n° 2 مكرر (ب) du 15/1/2017 ; absente de la page ETA,
      manshurat injoignable le 2026-12-12) ; prélèvement de la loi 2/2018 sur les cigarettes
      (75 piastres + 25 tous les trois ans jusqu'à 150, art. 40, cité en note par la version
      anglaise ETA) ; art. 37 (imputation sur l'impôt du tableau) ; arrêtés sur le seuil de
      500 000 ; règlement 66/2017 (capturé le 2026-12-15, non lu : déduction, remboursement) et ses
      modifications : arrêtés 329/2017 (délais de déclaration, capturé), 24/2023, 417/2025 (lu le
      2026-12-15) ; arrêtés 418 et 420/2025 (contrats de construction, procédures).
- [x] 2026-12-11 (point 5) : règlement 2437/2021 art. 57, 59-60, 132-133 lus (couche texte) :
      accidents du travail 0,5-1 % selon le risque **sans barème publié**, taux réduit de moitié
      (secteur public, employeurs autorisés) ; hausse d'un point « tous les sept ans à compter du
      1/1/2020 » ; pension complémentaire facultative 10 %. Loi 2/2018 : loi d'émission art. 1, 3, 5
      (en vigueur juillet 2018 ; chronologie corrigée : était « janvier 2018 »), tableaux 3 (ticket
      modérateur), 4 (+7 %/an), 5 (six phases, `tbl-sc-uhi-phases`) lus sur fac-similé ; décret
      909/2018 capturé (manshurat, fac-similé JO n° 18 مكرر (أ)) et lu (art. 4-7 du décret, art. 38,
      46 du règlement) ; gouvernorats en service et cotisations des démunis (البيان المالي 2026/27 p. 127,
      133). Référence `dec909-2018` ajoutée. Registre sources-mena mis à jour.
- [ ] Cotisations, reste : barème des classes de risque (arrêté de l'Autorité ?) ; date effective
      de la première hausse d'un point (1/1/2027 ?) ; bornes 2021-2026 dans un texte publié ; dates
      de démarrage par gouvernorat (décisions) ; modifications de la loi 2/2018 ; prélèvements
      affectés (tabac, péages, licences : montants de l'art. 40 non reportés dans la page).
- [ ] Ancres de registre `#r-…` posées à la main dans les blocs repliés (pas par `socle-engendrer`).
- [ ] Lacunes documentaires inchangées : décret-loi 96/2015 introuvable (grille 2015-2017) ; JO
      d'origine de la loi 11/1991 (celui de 91/2005 trouvé le 2026-12-10) ; fin de l'impôt temporaire de 44/2014.
- [x] Glossaire : termes des trois chapitres (contribution wage, table tax, classes) — faits le
      2026-12-10 (salaire-cotisation, tableau-tva, classes-revenu).

## Corrections faites en route
- 2026-12-08 : registre sources-mena, loi 12/2021 (2019/20) — l'« écart de 10 000 EGP » entre
  la somme des chapitres et le total des dépenses était une erreur d'addition (somme exacte).

- [x] 2026-12-10 : barème d'origine de la loi 91/2005 lu sur le scan du JO n° 23 تابع du 9/6/2005
      (ETA, `law_no.91-2005.pdf`, 71 images de page avec l'en-tête du JO ; capturé dans sources-mena
      `jo-loi-91-2005-ir-ar.pdf`) : art. 7 (au-delà de 5 000), art. 8 (10 / 15 / 20 %, seuils
      20 000 et 40 000, arrondi à la dizaine inférieure), p. 11 ; art. 13/1 (4 000), p. 13 ;
      promulgation art. 9 (salaires au 1er du mois suivant la publication, autres revenus dès
      l'exercice 2005), p. 5. Registre `verifie` ; publié dans `impot-revenu.qmd` (tableau des
      ruptures, étape 2, colonne 2005 de `tbl-it-2011-2013`, ligne `r-ir-2005`, § renommé
      « 2005-2016 ») ; référence `loi91-2005` → JO (ETA). Autre scan du même numéro :
      nib.gov.eg (36 images, 300 dpi, deux pages par image), non capturé.
