"""Écrit site/references.json (CSL-JSON) : références admissibles du volume.

    uv run python scripts/references.py
"""

import json
from pathlib import Path

SORTIE = Path(__file__).resolve().parent.parent / "site" / "references.json"
EG = "Égypte"


def loi(id_, titre, date, note, url=None):
    r = {"id": id_, "type": "legislation", "title": titre, "jurisdiction": EG,
         "issued": {"date-parts": [list(date)]}, "note": note}
    if url:
        r["URL"] = url
    return r


def mof(id_, titre, annee, note, url=None):
    r = {"id": id_, "type": "report", "title": titre,
         "author": [{"literal": "Ministère des Finances (Égypte)"}],
         "issued": {"date-parts": [[annee]]}, "language": "ar", "note": note}
    if url:
        r["URL"] = url
    return r


REFS = [
    # Lois de règlement (comptes définitifs)
    loi("cd2016-17", "Loi de règlement du compte définitif du budget de l'État, exercice 2016/17",
        (2018, 6, 5), "الجريدة الرسمية n° 22 bis (ج) du 5 juin 2018 ; tableau 1 « الصورة الإجمالية »."),
    loi("cd2017-18", "Loi de règlement du compte définitif du budget de l'État, exercice 2017/18",
        (2019, 4, 24), "الجريدة الرسمية n° 16 bis (ك) du 24 avril 2019 ; tableau 1."),
    loi("cd2018-19", "Loi de règlement du compte définitif du budget de l'État, exercice 2018/19",
        (2020, 6, 24), "الجريدة الرسمية n° 25 bis (هـ) du 24 juin 2020 ; tableau 1.",
        "https://mof.gov.eg/ar/financial-data/final-account"),
    loi("loi12-2021", "Loi n° 12 de 2021 portant règlement du compte définitif du budget de l'État, exercice 2019/20",
        (2021, 5, 31), "الجريدة الرسمية n° 21 bis (أ) du 31 mai 2021 ; art. 1-2 et tableau 1."),
    loi("loi28-2022", "Loi n° 28 de 2022 portant règlement du compte définitif du budget de l'État, exercice 2020/21",
        (2022, 5, 26), "الجريدة الرسمية n° 21 (تابع) du 26 mai 2022 ; art. 1-4."),
    loi("loi32-2023", "Loi n° 32 de 2023 portant règlement du compte définitif du budget de l'État, exercice 2021/22",
        (2023, 6, 19), "الجريدة الرسمية n° 24 bis (د) du 20 juin 2023 ; art. 1-4.",
        "https://mksegypt.org/ar/laws/17367"),
    loi("loi16-2025", "Loi n° 16 de 2025 portant règlement du compte définitif du budget de l'État, exercice 2023/24",
        (2025, 5, 13), "الجريدة الرسمية n° 19 bis (ج) du 13 mai 2025 ; art. 1-4 et tableau 1 (colonne 2022/23 comprise)."),
    loi("loi12-2026", "Loi n° 12 de 2026 portant règlement du compte définitif du budget de l'État, exercice 2024/25",
        (2026, 6, 4), "الجريدة الرسمية n° 23 تابع (أ) du 4 juin 2026 ; art. 1-5 et 10.",
        "https://mksegypt.org/ar/laws/24669"),
    loi("loi91-2023", "Loi n° 91 de 2023 portant budget de l'État pour l'exercice 2023/24",
        (2023, 6, 30), "Texte et tableaux 1-3 reproduits par mksegypt.org.",
        "https://mksegypt.org/ar/laws/17432"),
    # Textes des dispositifs
    loi("dec540-2015", "Décision du Président du Conseil des ministres n° 540 de 2015 (programme Takāful et Karāma)",
        (2015, 3, 11), "الوقائع المصرية n° 10 bis (د) du 11 mars 2015."),
    loi("loi12-2025", "Loi n° 12 de 2025 sur la sécurité sociale (الضمان الاجتماعي)",
        (2025, 4, 3), "الجريدة الرسمية n° 14 (تابع) du 3 avril 2025 ; abroge la loi n° 137 de 2010."),
    loi("loi91-2005", "Loi n° 91 de 2005 relative à l'impôt sur le revenu",
        (2005,), "Règlement d'application : décret n° 991 de 2005.",
        "https://www.wipo.int/wipolex/en/legislation/details/19870"),
    loi("loi151-2026", "Loi n° 151 de 2026 modifiant certaines dispositions de la loi relative à l'impôt sur le revenu",
        (2026, 7, 28), "En vigueur le lendemain de sa publication.", "https://lawhub.info/eg/?p=19390"),
    loi("loi67-2016", "Loi n° 67 de 2016 relative à la taxe sur la valeur ajoutée",
        (2016,), "Administration fiscale égyptienne (ETA).", "https://www.eta.gov.eg/"),
    loi("loi206-2020", "Loi n° 206 de 2020 relative aux procédures fiscales unifiées", (2020,), ""),
    loi("loi148-2019", "Loi n° 148 de 2019 sur les assurances sociales et les pensions",
        (2019, 8, 19), "الجريدة الرسمية n° 33 bis (أ) du 19 août 2019.",
        "https://manshurat.org/node/61247"),
    # Documents budgétaires
    {"id": "worldbank-p145699", "type": "report",
     "title": "Strengthening Social Safety Net Project (P145699) : audited financial statements, 2014/15-2023/24",
     "author": [{"literal": "Banque mondiale"}], "issued": {"date-parts": [[2024]]},
     "note": "États « Fund Accountability Statement » audités du programme Takāful et Karāma.",
     "URL": "https://documents.worldbank.org/en/publication/documents-reports/documentlist?projectid_s=P145699"},
    {"id": "worldbank-icr2024", "type": "report",
     "title": "Strengthening Social Safety Net Project : Implementation Completion and Results Report",
     "author": [{"literal": "Banque mondiale"}], "issued": {"date-parts": [[2024]]}},
    {"id": "ari2025", "type": "report", "title": "Egypt's Takaful and Karama Program",
     "author": [{"literal": "Arab Reform Initiative"}], "issued": {"date-parts": [[2025, 4]]},
     "URL": "https://www.arab-reform.net/wp-content/uploads/2025/04/Egypts-Takaful-and-Karama-program.pdf"},
]
for annee in [2016, 2022, 2023, 2024]:
    REFS.append({"id": f"capmas-services-sociaux-{annee}", "type": "report",
                 "title": f"النشرة السنوية لإحصاءات الخدمات الاجتماعية {annee} (bulletin annuel des statistiques des services sociaux)",
                 "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[annee]]},
                 "language": "ar", "URL": "https://www.capmas.gov.eg/"})
for debut in range(2015, 2027):
    ex = f"{debut}/{str(debut + 1)[2:]}"
    REFS.append(mof(f"bayan{debut}", f"البيان المالي عن مشروع الموازنة العامة للدولة {ex} (exposé financier du budget {ex})",
                    debut, "Tableau « الدعم والمنح والمزايا الاجتماعية » ; section « مخصصات الأمان الاجتماعي ».",
                    "https://mof.gov.eg/ar/financial-data/citizens-budget"))

SORTIE.write_text(json.dumps(REFS, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(REFS), "références →", SORTIE.relative_to(SORTIE.parent.parent))
