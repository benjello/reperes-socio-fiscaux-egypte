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
