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
    "impots": "Impôts",
    "dons": "Dons",
    "autres_recettes": "Autres recettes",
    "recettes": "Recettes",
    "salaires": "Salaires et rémunérations",
    "biens_services": "Achats de biens et services",
    "interets": "Intérêts",
    "subventions_prestations": "Subventions, dons et prestations sociales",
    "autres_depenses": "Autres dépenses",
    "investissements": "Investissements",
    "depenses": "Dépenses",
}

# Regroupement des ~60 postes du tableau « الدعم والمنح والمزايا الاجتماعية » en neuf familles.
FAMILLES = {
    "Produits pétroliers": ["produits_petroliers", "taxes_produits_petroliers"],
    "Électricité": ["electricite"],
    "Denrées rationnées et pain": ["aliments_rationnes"],
    "Autres biens (agriculteurs, médicaments, eau)": [
        "agriculteurs", "medicaments_lait_infantile", "eau"],
    "Contributions aux caisses de retraite": ["contributions_caisses_retraite"],
    "Assistance sociale (pension ḍamān, Takāful et Karāma)": [
        "daman", "takaful_karama", "daman_takaful_karama", "daman_takaful_karama_pension_enfant",
        "pension_enfant", "aides_affaires_sociales"],
    "Santé (assurance santé, soins aux frais de l'État)": [
        "assurance_sante_eleves", "assurance_sante_femmes_chefs", "assurance_sante_jeunes_enfants",
        "assurance_sante_universelle_demunis", "assurance_sante_demunis_daman",
        "assurance_sante_paysans", "assurance_sante_demunis", "soins_citoyens"],
    "Autres services sociaux (transports, dons, logement…)": [
        "transport_voyageurs", "abonnements_etudiants_rail", "abonnements_etudiants_metro",
        "abonnements_etudiants", "lignes_non_rentables_rail", "privileges_rail_metro",
        "effet_impot_foncier", "emploi_jeunes", "autres_prestations_sociales", "dons_aides"],
    "Développement et activités économiques": [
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
    dep = t.loc["Dépenses"]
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
    """Nombre à la française (espace fine insécable des milliers, virgule décimale)."""
    if pd.isna(x):
        return "–"
    s = f"{x:,.{dec}f}".replace(",", "\u202f").replace(".", ",")
    return s


POSTES_SOLIDARITE = {
    "takaful": "Takāful",
    "karama": "Karāma",
    "takaful_karama": "Takāful et Karāma (non séparés)",
    "pensions_mss": "Pension de sécurité sociale (ḍamān)",
    "aides_mss": "Aides ponctuelles",
}


def solidarite_tableau(colonne: str = "valeur_m_egp") -> "pd.DataFrame":
    """Versements (millions d'EGP) ou bénéficiaires par exercice et par prestation."""
    d = solidarite()
    t = d.pivot(index="exercice", columns="poste", values=colonne)
    t = t[[c for c in POSTES_SOLIDARITE if c in t]].rename(columns=POSTES_SOLIDARITE)
    t.columns.name = None
    return t


def transferts_bm() -> "pd.DataFrame":
    """Transferts du programme payés sur fonds du ministère des Finances (millions d'EGP) et
    sur le prêt de la Banque mondiale (millions d'USD), états audités."""
    d = pd.read_csv(DATA / "takaful-karama-transferts.csv")
    out = pd.DataFrame({
        "Fonds du ministère des Finances (M EGP)": d["mof_egp_annee"] / 1e6,
        "Prêt de la Banque mondiale (M USD)": d["ibrd_usd_annee"] / 1e6,
    })
    partiel = {"2014/15": " (mars-juin 2015)", "2023/24": " (juillet 2023-janvier 2024)"}
    out.index = (d["annee"] + d["annee"].map(partiel).fillna("")
                 + d["statut"].map({"deduit": " (déduit des cumuls)", "lu": ""}))
    out.index.name = "exercice"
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
