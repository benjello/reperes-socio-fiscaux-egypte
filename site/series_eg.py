"""Lecture des séries figées (data/series) pour les pages du site.

Les séries sont des instantanés versionnés : le rendu ne lit jamais la source vive. Les
regroupements ci-dessous ne font qu'additionner des postes publiés ; ils sont documentés dans
les pages (« Comment ces repères sont constitués »).
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data" / "series"

LIBELLES_BUDGET = {
    "impots": "Taxes",
    "dons": "Grants",
    "autres_recettes": "Other revenue",
    "recettes": "Revenue",
    "salaires": "Wages and compensation",
    "biens_services": "Purchases of goods and services",
    "interets": "Interest",
    "subventions_prestations": "Subsidies, grants and social benefits",
    "autres_depenses": "Other expenditure",
    "investissements": "Investments",
    "depenses": "Expenditure",
}

# Regroupement des ~60 postes du tableau « الدعم والمنح والمزايا الاجتماعية » en neuf familles.
FAMILLES = {
    "Petroleum products": ["produits_petroliers", "taxes_produits_petroliers"],
    "Electricity": ["electricite"],
    "Ration goods and bread": ["aliments_rationnes"],
    "Other goods (farmers, medicines, water)": [
        "agriculteurs", "medicaments_lait_infantile", "eau"],
    "Contributions to pension funds": ["contributions_caisses_retraite"],
    "Social assistance (ḍamān pension, Takāful and Karāma)": [
        "daman", "takaful_karama", "daman_takaful_karama", "daman_takaful_karama_pension_enfant",
        "pension_enfant", "aides_affaires_sociales"],
    "Health (health insurance, treatment at State expense)": [
        "assurance_sante_eleves", "assurance_sante_femmes_chefs", "assurance_sante_jeunes_enfants",
        "assurance_sante_universelle_demunis", "assurance_sante_demunis_daman",
        "assurance_sante_paysans", "assurance_sante_demunis", "soins_citoyens"],
    "Other social services (transport, grants, housing…)": [
        "transport_voyageurs", "abonnements_etudiants_rail", "abonnements_etudiants_metro",
        "abonnements_etudiants", "lignes_non_rentables_rail", "privileges_rail_metro",
        "effet_impot_foncier", "emploi_jeunes", "autres_prestations_sociales", "dons_aides"],
    "Development and economic activities": [
        "total_developpement", "total_activites_eco", "credits_globaux_entites",
        "besoins_additionnels_reserves"],
}


def budget() -> pd.DataFrame:
    """Grandes masses réalisées, milliards d'EGP, une ligne par poste, une colonne par exercice."""
    d = pd.read_csv(DATA / "budget-realise.csv")
    t = d.pivot(index="poste", columns="exercice", values="egp") / 1e9
    t = t.loc[list(LIBELLES_BUDGET)].rename(index=LIBELLES_BUDGET)
    t.index.name = None
    t.columns.name = None
    return t


def parts_depenses() -> pd.DataFrame:
    """Part de chaque chapitre dans les dépenses réalisées (%)."""
    t = budget()
    dep = t.loc["Expenditure"]
    lignes = [v for k, v in LIBELLES_BUDGET.items()
              if k not in ("impots", "dons", "autres_recettes", "recettes", "depenses")]
    return t.loc[lignes] / dep * 100


def chapitre4_long() -> pd.DataFrame:
    """Chapitre 4 réalisé, millions d'EGP : pour chaque exercice, la dernière édition publiée."""
    d = pd.read_csv(DATA / "chapitre4-realise.csv")
    derniere = d.groupby("annee")["edition"].transform("max")
    return d[d["edition"] == derniere]


def chapitre4_familles() -> pd.DataFrame:
    """Chapitre 4 réalisé par famille (milliards d'EGP), exercices en lignes ; contrôle du total."""
    d = chapitre4_long()
    p = d.pivot(index="annee", columns="code", values="millions_egp").fillna(0)
    out = pd.DataFrame({f: p[[c for c in codes if c in p]].sum(axis=1)
                        for f, codes in FAMILLES.items()})
    ecart = (out.sum(axis=1) - p["total_chapitre4"]).abs()
    assert (ecart <= 3).all(), ecart[ecart > 3]  # arrondis du tableau publié
    out["Total"] = p["total_chapitre4"]
    out.index.name = None
    return out / 1000


def solidarite() -> pd.DataFrame:
    """Versements du ministère de la Solidarité (CAPMAS), millions d'EGP et bénéficiaires."""
    return pd.read_csv(DATA / "solidarite-versements.csv")


def fmt(x: float, dec: int = 1) -> str:
    """Nombre à l'anglaise (virgule des milliers, point décimal), comme le guide jordanien."""
    if pd.isna(x):
        return "–"
    return f"{x:,.{dec}f}"


POSTES_SOLIDARITE = {
    "takaful": "Takāful",
    "karama": "Karāma",
    "takaful_karama": "Takāful and Karāma (not separated)",
    "pensions_mss": "Social security pension (ḍamān)",
    "aides_mss": "One-off aid",
}


def solidarite_tableau(colonne: str = "valeur_m_egp") -> "pd.DataFrame":
    """Versements (millions d'EGP) ou bénéficiaires par exercice et par prestation."""
    d = solidarite()
    t = d.pivot(index="exercice", columns="poste", values=colonne)
    t = t[[c for c in POSTES_SOLIDARITE if c in t]].rename(columns=POSTES_SOLIDARITE)
    t.columns.name = None
    t.index.name = "fiscal year"
    return t


def transferts_bm() -> "pd.DataFrame":
    """Transferts du programme payés sur fonds du ministère des Finances (millions d'EGP) et
    sur le prêt de la Banque mondiale (millions d'USD), états audités."""
    d = pd.read_csv(DATA / "takaful-karama-transferts.csv")
    out = pd.DataFrame({
        "Ministry of Finance funds (EGP m)": d["mof_egp_annee"] / 1e6,
        "World Bank loan (USD m)": d["ibrd_usd_annee"] / 1e6,
    })
    partiel = {"2014/15": " (March-June 2015)", "2023/24": " (July 2023-January 2024)"}
    out.index = (d["annee"] + d["annee"].map(partiel).fillna("")
                 + d["statut"].map({"deduit": " (derived from cumulative totals)", "lu": ""}))
    out.index.name = "fiscal year"
    return out


# --- Prix : IPC urbain de CAPMAS en moyenne d'exercice -----------------------------------------
BASE_CONSTANTS = "2024/25"


def ipc() -> pd.DataFrame:
    """IPC urbain (CAPMAS), moyenne d'exercice, rebasé BASE_CONSTANTS = 100.

    Indices publiés (base 2018/19 = 100) de 2015/16 à 2024/25. Avant 2015/16, CAPMAS ne publie
    que le taux d'inflation d'exercice dans la base actuelle : l'indice est rétropolé en chaînant
    ces taux (I[n-1] = I[n] / (1 + taux[n]/100)) ; colonne `chaine` = True. Contrôle : sur
    2015/16-2024/25, le chaînage des taux publiés reproduit les indices publiés à 0,15 point près.
    """
    d = pd.read_csv(DATA / "ipc-urbain-exercice.csv").set_index("exercice")
    idx = d["indice_2018_19"].copy()
    chaine = idx.isna()
    ex = list(d.index)
    for i in range(len(ex) - 1, 0, -1):  # du plus récent au plus ancien
        if pd.isna(idx[ex[i - 1]]):
            idx[ex[i - 1]] = idx[ex[i]] / (1 + d.loc[ex[i], "taux_pct"] / 100)
    publie = d["indice_2018_19"].dropna()
    for a, b in zip(publie.index[:-1], publie.index[1:]):
        assert abs(publie[a] * (1 + d.loc[b, "taux_pct"] / 100) - publie[b]) <= 0.15, (a, b)
    return pd.DataFrame({"indice": idx / idx[BASE_CONSTANTS] * 100, "chaine": chaine})


def en_constants(t: pd.DataFrame, axe: str = "columns") -> pd.DataFrame:
    """Convertit des montants courants en EGP de BASE_CONSTANTS (valeurs calculées).

    `axe` désigne où se trouvent les exercices : "columns" ou "index"."""
    i = ipc()["indice"]
    if axe == "columns":
        return t * 100 / i.reindex(t.columns).values
    return t.mul(100 / i.reindex(t.index).values, axis=0)


def exercices_chaines() -> list[str]:
    p = ipc()
    return list(p.index[p["chaine"]])


# --- PIB aux prix du marché (CAPMAS, annuaire statistique, d'après le ministère de la Planification)
def pib() -> pd.Series:
    """PIB aux prix du marché, milliards d'EGP courants, par exercice (2011/12-2024/25).

    Valeurs lues : annuaire 2024, tableau 17-2 (2012/13-2022/23) ; annuaire 2021, tableau 18-2
    (2011/12) ; notes PIB T4 du ministère de la Planification, tableau 3 (2023/24 : 13 903,
    préliminaire ; 2024/25 : 18 136,3, préliminaire). 2022/23-2024/25 en base 2021/22, les autres
    en base 2016/17.
    """
    return pd.read_csv(DATA / "pib-prix-marche.csv").set_index("exercice")["pib_md_egp"]


def en_part_du_pib(t: pd.DataFrame) -> pd.DataFrame:
    """Montants en milliards d'EGP (exercices en colonnes) → % du PIB (valeurs calculées).
    Les exercices sans PIB publié restent vides."""
    return t * 100 / pib().reindex(t.columns).values


# Recettes fiscales réalisées par impôt (tableaux d'impôts du البيان المالي, colonnes « فعلى »).
POSTES_IMPOTS = {
    "ir_salaires": "Personal income tax: wages",
    "ir_activites": "Personal income tax: business and professions",
    "ir_fonciere": "Personal income tax: real estate",
    "is_total": "Corporate profits tax",
    "divers_bons_obligations": "Tax on Treasury bills and bonds",
    "autres_revenu": "Other income taxes (stamp, capital, other)",
    "tva_biens_total": "VAT on goods",
    "services_total": "VAT on services",
    "tableau_total": "Table tax (tobacco, petroleum, other)",
    "douanes": "Customs duties",
    "autres_impots": "Other taxes",
}


def impots_long() -> pd.DataFrame:
    """Recettes fiscales réalisées, millions d'EGP : pour chaque exercice et chaque poste, la
    dernière édition qui le donne (l'édition 2025/26 n'a ni TVA ni douanes lisibles)."""
    d = pd.read_csv(DATA / "impots-realise.csv")
    d = d[(d["tableau"] != "synthese") | d["code"].isin(["autres_impots", "total_impots"])]
    # « autres impôts » : le tableau détaillé prime sur la synthèse pour les exercices qu'il couvre
    detail = set(d.loc[(d["tableau"] == "autres") & (d["code"] == "autres_impots"), "annee"])
    d = d[~((d["tableau"] == "synthese") & (d["code"] == "autres_impots")
            & d["annee"].isin(detail))]
    derniere = d.groupby(["annee", "code"])["edition"].transform("max")
    return d[d["edition"] == derniere]


def impots_postes() -> pd.DataFrame:
    """Recettes fiscales par poste (milliards d'EGP), exercices en lignes ; contrôle du total.

    Regroupements (sommes de lignes publiées) : activités = commerciales et industrielles +
    professions + cessions immobilières ; autres impôts sur le revenu = impôts généraux moins
    personnes physiques, sociétés et bons du Trésor (capitaux mobiliers, timbre, solidarité,
    plus-values, autres).
    """
    p = impots_long().pivot(index="annee", columns="code", values="millions_egp").fillna(0)
    out = pd.DataFrame(index=p.index)
    out["ir_salaires"] = p["ir_salaires"]
    out["ir_activites"] = (p["ir_commercial_industriel"] + p["ir_professions"]
                           + p.get("ir_cessions_immobilieres", 0))
    out["ir_fonciere"] = p["ir_fonciere"]
    out["is_total"] = p["is_total"]
    out["divers_bons_obligations"] = p["divers_bons_obligations"]
    out["autres_revenu"] = (p["impots_generaux"] - p["ir_pp_total"] - p["is_total"]
                            - p["divers_bons_obligations"])
    for c in ("tva_biens_total", "services_total", "tableau_total", "douanes", "autres_impots"):
        out[c] = p[c]
    ecart = (out.sum(axis=1) - p["total_impots"]).abs()
    assert (ecart <= 3).all(), ecart[ecart > 3]  # arrondis du tableau publié
    out = out.rename(columns=POSTES_IMPOTS)
    out["Total taxes"] = p["total_impots"]
    out.index.name = None
    return out / 1000


GRANDS_IMPOTS = {
    "impots_generaux": "Taxes on income and profits",
    "tva": "VAT (general sales tax until 2015/16)",
    "douanes": "Customs duties",
    "autres_impots": "Other taxes",
    "total_impots": "Total taxes",
}
AUTRES_IMPOTS = {
    "autres_developpement_ressources": "Resource development fee",
    "autres_redevance_suez": "Suez Canal royalty",
    "autres_consulaires": "Consular fees",
    "autres_ports_phares": "Port and lighthouse dues",
    "autres_terrains": "Tax on land",
    "autres_batiments": "Tax on buildings",
    "autres_terrains_batiments": "Tax on land and buildings",
    "autres_transfert_propriete": "Property transfer fees",
    "autres_transit_sumed": "SUMED pipeline transit fees",
    "autres_frais_importation": "Administrative fees on imports",
    "autres_permis_travail": "Work permit fees",
    "autres_autres": "Other tax revenue",
    "autres_impots": "Total other taxes",
}


def impots_grands() -> pd.DataFrame:
    """Grandes catégories d'impôts (milliards d'EGP), une ligne par catégorie, exercices en
    colonnes ; contrôle : les quatre catégories font le total (±3 millions d'arrondis)."""
    p = impots_long().pivot(index="annee", columns="code", values="millions_egp")
    t = p[list(GRANDS_IMPOTS)]
    ecart = (t.iloc[:, :4].sum(axis=1) - t["total_impots"]).abs()
    assert (ecart <= 3).all(), ecart[ecart > 3]
    t = t.rename(columns=GRANDS_IMPOTS).T / 1000
    t.columns.name = None
    return t


def impots_autres() -> pd.DataFrame:
    """Détail du tableau « الضرائب الأخرى » (milliards d'EGP), lignes = postes, exercices en
    colonnes. Chaque exercice vient en bloc de la dernière édition qui donne ce tableau (et non
    poste par poste) : l'édition 2024/25 fusionne terrains et bâtiments (« ضريبة الأراضى والمبانى »),
    que les autres éditions séparent."""
    d = pd.read_csv(DATA / "impots-realise.csv")
    d = d[d["tableau"] == "autres"]
    d = d[d["edition"] == d.groupby("annee")["edition"].transform("max")]
    p = d.pivot(index="annee", columns="code", values="millions_egp")
    p = p[[c for c in AUTRES_IMPOTS if c in p.columns]]
    # une seule ligne terrains + bâtiments (somme des lignes publiées, ou ligne fusionnée de 2024/25)
    p["autres_terrains_batiments"] = p["autres_terrains_batiments"].fillna(
        p.pop("autres_terrains").fillna(0) + p.pop("autres_batiments").fillna(0))
    p = p[[c for c in AUTRES_IMPOTS if c in p.columns]]
    ecart = (p.drop(columns="autres_impots").sum(axis=1, min_count=1) - p["autres_impots"]).abs()
    assert (ecart <= 3).all(), ecart[ecart > 3]
    t = p.rename(columns=AUTRES_IMPOTS).T / 1000
    t.columns.name = None
    return t
