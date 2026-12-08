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
        (2015, 3, 11), "الجريدة الرسمية n° 10 مكرر (د) du 11 mars 2015, p. 8-12 ; en vigueur le lendemain de sa publication.",
        "https://manshurat.org/node/9318"),
    loi("dec1160-2014", "Décision du Président du Conseil des ministres n° 1160 de 2014 fixant le prix de vente de l'essence",
        (2014, 7, 3), "الجريدة الرسمية n° 27 (تابع) du 3 juillet 2014, p. 5-6 ; en vigueur le 5 juillet 2014.",
        "https://www.petroleum.gov.eg/ar-eg/investment/rules-decisions/Pages/pricing-rules.aspx"),
    loi("dec1435-2017", "Décision du Président du Conseil des ministres n° 1435 de 2017 relevant les prix des carburants",
        (2017, 6, 28), "الجريدة الرسمية n° 25 مكرر du 28 juin 2017, p. 3-4 ; en vigueur le 29 juin 2017.",
        "https://www.petroleum.gov.eg/ar-eg/investment/rules-decisions/Pages/pricing-rules.aspx"),
    loi("dec1130-2018", "Décision du Président du Conseil des ministres n° 1130 de 2018 fixant le prix de vente de produits pétroliers",
        (2018, 6, 13), "الجريدة الرسمية n° 23 مكرر (هـ) du 13 juin 2018, p. 3-4 ; en vigueur le 16 juin 2018.",
        "https://manshurat.org/node/44896"),
    loi("dec2764-2018", "Décision du Président du Conseil des ministres n° 2764 de 2018 (commission de suivi du mécanisme de tarification automatique des produits pétroliers)",
        (2018, 12, 30), "الجريدة الرسمية n° 52 مكرر (أ) du 30 décembre 2018, p. 2-3.",
        "https://manshurat.org/node/48199"),
    # Carburants après 2019 : décisions du ministre du Pétrole (الوقائع المصرية, dépôt du SIS)
    loi("decp315-2023", "Décision du ministre du Pétrole n° 315 de 2023 fixant le prix du kérosène et du gazole",
        (2023, 5, 3), "الوقائع المصرية n° 98 تابع (د) du 3 mai 2023 ; en vigueur le 4 mai 2023.",
        "https://mediadr.sis.gov.eg/handle/123456789/26915"),
    loi("decp282-2024", "Décision du ministre du Pétrole n° 282 de 2024 fixant le prix de vente de produits pétroliers",
        (2024, 3, 21), "الوقائع المصرية n° 68 تابع (أ) du 21 mars 2024 ; en vigueur le 22 mars 2024.",
        "https://mediadr.sis.gov.eg/handle/123456789/56592"),
    loi("decp1595-2024", "Décision du ministre du Pétrole n° 1595 de 2024 fixant le prix de vente de produits pétroliers",
        (2024, 7, 24), "الوقائع المصرية n° 159 تابع (أ) du 24 juillet 2024 ; en vigueur le 25 juillet 2024.",
        "https://mediadr.sis.gov.eg/handle/123456789/70968"),
    loi("decp1760-2024", "Décision du ministre du Pétrole n° 1760 de 2024 fixant le prix de vente de produits pétroliers",
        (2024, 10, 17), "الوقائع المصرية n° 229 (تابع) du 17 octobre 2024 ; en vigueur le 18 octobre 2024.",
        "https://mediadr.sis.gov.eg/handle/123456789/75665"),
    loi("decp244-2026", "Décision du ministre du Pétrole n° 244 de 2026 fixant le prix de vente de produits pétroliers",
        (2026, 3, 9), "الوقائع المصرية n° 57 (تابع) du 10 mars 2026 ; en vigueur le 10 mars 2026.",
        "https://mediadr.sis.gov.eg/handle/123456789/122933"),
    {"id": "mop-comite-2022-07", "type": "report",
     "title": "بشأن قرار لجنة التسعير التلقائي للمنتجات البترولية (communiqué du comité de tarification automatique), 13 juillet 2022",
     "author": [{"literal": "Ministère du Pétrole et des Ressources minérales (Égypte)"}],
     "issued": {"date-parts": [[2022, 7, 13]]}, "language": "ar",
     "note": "Communiqué diffusé par le Service d'information de l'État (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/5332"},
    {"id": "mop-comite-2023-03", "type": "report",
     "title": "بيان صحفى بشأن قرار لجنة التسعير التلقائي للمنتجات البترولية (communiqué du comité de tarification automatique), 1er mars 2023",
     "author": [{"literal": "Ministère du Pétrole et des Ressources minérales (Égypte)"}],
     "issued": {"date-parts": [[2023, 3, 1]]}, "language": "ar",
     "note": "Communiqué diffusé par le Service d'information de l'État (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/21280"},
    {"id": "cm-electricite-2023-08", "type": "report",
     "title": "مجلس الوزراء يوافق على استصدار قرار بتثبيت أسعار بيع الكهرباء المطبقة حالياً حتى أول يناير 2024 (communiqué du Conseil des ministres), 17 août 2023",
     "author": [{"literal": "Conseil des ministres (Égypte)"}],
     "issued": {"date-parts": [[2023, 8, 17]]}, "language": "ar",
     "note": "Communiqué diffusé par le Service d'information de l'État (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/34693"},
    {"id": "moere-2026-04", "type": "report",
     "title": "زيادة أسعار بعض شرائح استهلاك الكهرباء التجاري والمنزلي (communiqué du ministère de l'Électricité), 4 avril 2026",
     "author": [{"literal": "Ministère de l'Électricité et des Énergies renouvelables (Égypte)"}],
     "issued": {"date-parts": [[2026, 4, 4]]}, "language": "ar",
     "note": "Communiqué diffusé par le Service d'information de l'État (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/128175"},
    {"id": "moere-2026-08", "type": "report",
     "title": "تثبيت اسعار الكهرباء للشريحة الأولى وتعريفة محاسبية جديدة لباقي شرائح الاستخدامات المنزلية (communiqué du ministère de l'Électricité), 2 août 2026",
     "author": [{"literal": "Ministère de l'Électricité et des Énergies renouvelables (Égypte)"}],
     "issued": {"date-parts": [[2026, 8, 2]]}, "language": "ar",
     "note": "Communiqué diffusé par le Service d'information de l'État (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/132446"},
    # Électricité : fac-similés diffusés par le régulateur (EgyptERA)
    loi("dec1257-2014", "Décision du Président du Conseil des ministres n° 1257 de 2014 (hausse graduelle des prix de l'électricité sur cinq ans)",
        (2014, 7, 17), "الجريدة الرسمية n° 29 (تابع) du 17 juillet 2014, p. 2-7 ; art. 1 et tables annexées (2014/15 à 2018/19).",
        "https://egyptera.org/ar/Download/pdf/2014-2015.PDF"),
    loi("dec2259-2015", "Décision du Président du Conseil des ministres n° 2259 de 2015 modifiant les prix de l'électricité pour 2015/16",
        (2015, 8, 18), "الجريدة الرسمية n° 33 مكرر (ج) du 19 août 2015 ; en vigueur au 1er juillet 2015.",
        "https://egyptera.org/ar/Download/pdf/2015-2016.PDF"),
    loi("decelec-2016", "Décision du ministre de l'Électricité et des Énergies renouvelables du 8 août 2016 (tarifs 2016/17)",
        (2016, 8, 8), "Original signé (numéro manuscrit) ; en vigueur au 1er juillet 2016.",
        "https://egyptera.org/ar/Download/pdf/2016-2017.PDF"),
    loi("decelec312-2017", "Décision du ministre de l'Électricité n° 312 de 2017 (tarifs 2017/18)",
        (2017, 7, 10), "الوقائع المصرية n° 155 (تابع) du 10 juillet 2017, annexe 1.",
        "https://egyptera.org/ar/Download/pdf/2017-2018.pdf"),
    loi("decelec157-2018", "Décision du ministre de l'Électricité n° 157 de 2018 (tarifs 2018/19)",
        (2018, 6, 12), "الوقائع المصرية n° 135 (تابع) du 12 juin 2018, annexe 1.",
        "https://egyptera.org/ar/Download/pdf/ElecNewTariff2018.PDF"),
    loi("decelec111-2019", "Décision du ministre de l'Électricité n° 111 de 2019 (tarifs 2019/20)",
        (2019, 5, 21), "الوقائع المصرية n° 116 تابع (أ) du 21 mai 2019, annexes 1 et 2.",
        "https://egyptera.org/ar/Download/pdf/ElecNewTariff2019.PDF"),
    loi("decelec100-2020", "Décision du ministre de l'Électricité n° 100 de 2020 (tarifs 2020/21 à 2024/25)",
        (2020, 6, 9), "الوقائع المصرية n° 130 (تابع) du 9 juin 2020.",
        "https://egyptera.org/ar/download/pdf/2020_2025.pdf"),
    loi("decelec207-2023", "Décision du ministre de l'Électricité n° 207 de 2023 (report de la grille 2023/24)",
        (2023, 8, 17), "الوقائع المصرية n° 180 تابع (أ) du 17 août 2023 ; art. 1.",
        "https://egyptera.org/ar/download/Tarrifdesision.pdf"),
    loi("loi87-2015", "Décret-loi n° 87 de 2015 portant loi sur l'électricité",
        (2015, 7, 8), "الجريدة الرسمية n° 27 مكرر (ج) du 8 juillet 2015.",
        "https://egyptera.org/ar/SidePages/img/works/pdf/SitePDF/law2015.pdf"),
    {"id": "egyptera-tarif-2024", "type": "webpage",
     "title": "تعريفة بيع الكهرباء (tarifs de vente de l'électricité), janvier et août 2024",
     "author": [{"literal": "Agence de régulation de l'électricité et de protection du consommateur (EgyptERA)"}],
     "issued": {"date-parts": [[2024]]}, "accessed": {"date-parts": [[2026, 12, 8]]}, "language": "ar",
     "note": "Pages Tarrif2024N.aspx (du 1/1/2024 au 31/7/2024) et TarrifAug2024.aspx (à partir de la consommation d'août 2024).",
     "URL": "https://egyptera.org/ar/TarrifAug2024.aspx"},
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
for mois, num, url in [
        ("2019-12", "décembre 2019", "https://metadata.capmas.gov.eg/"),
        ("2020-07", "juillet 2020", "https://metadata.capmas.gov.eg/"),
        ("2025-12", "décembre 2025", "https://www.capmas.gov.eg:8080/api/Publication/SearchPublicationDetail?PublicationId=32&Year=2025")]:
    a, m = (int(x) for x in mois.split("-"))
    REFS.append({"id": f"capmas-ipc-{mois}", "type": "report",
                 "title": f"Bulletin mensuel de l'indice des prix à la consommation, {num}",
                 "language": "ar" if mois == "2025-12" else "en",
                 "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[a, m]]},
                 "note": "Tableau « Urban Egypt (Fiscal years) », indices et taux d'inflation d'exercice (base 2018/19 = 100)"
                         + ("; annexe 5 « Inflation Rates Series »." if mois == "2025-12" else "."),
                 "URL": url})
for annee, tab in [(2021, "18-2"), (2024, "17-2")]:
    REFS.append({"id": f"capmas-annuaire-{annee}", "type": "report",
                 "title": f"الكتاب الإحصائي السنوي {annee} (annuaire statistique {annee})",
                 "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[annee]]},
                 "language": "ar",
                 "note": f"Chapitre des comptes nationaux, tableau {tab} « الموارد والاستخدامات الكلية للاقتصاد المصري » "
                         "(PIB aux prix du marché, prix courants), d'après le ministère de la Planification.",
                 "URL": f"https://www.capmas.gov.eg:8080/api/Publication/SearchPublicationDetail?PublicationId=166&Year={annee}"})
for ex, page, url in [
        ("2023/24", 10, "https://mped.gov.eg/adminpanel/sharedFiles/GDP__Note_Eng-2_0ef.pdf"),
        ("2024/25", 18, "https://mped.gov.eg/adminpanel/sharedFiles/%5BGDP_Note_Q4_FY24-25%5D_English_version_-_30_Sept._f39.pdf")]:
    a = 2000 + int(ex[2:4]) + 1
    REFS.append({"id": f"mped-pib-{ex.replace('/', '-')}", "type": "report",
                 "title": f"GDP Note, Q4 and fiscal year {ex}",
                 "author": [{"literal": "Ministère de la Planification, du Développement économique et de la Coopération internationale (Égypte)"}],
                 "issued": {"date-parts": [[a]]}, "language": "en",
                 "note": f"Tableau 3 « GDP at market prices », exercice {ex}, prix courants (PDF p. {page}) ; estimation préliminaire.",
                 "URL": url})
for debut in range(2015, 2027):
    ex = f"{debut}/{str(debut + 1)[2:]}"
    REFS.append(mof(f"bayan{debut}", f"البيان المالي عن مشروع الموازنة العامة للدولة {ex} (exposé financier du budget {ex})",
                    debut, "Tableau « الدعم والمنح والمزايا الاجتماعية » ; section « مخصصات الأمان الاجتماعي ».",
                    "https://mof.gov.eg/ar/financial-data/citizens-budget"))

SORTIE.write_text(json.dumps(REFS, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(REFS), "références →", SORTIE.relative_to(SORTIE.parent.parent))
