"""Écrit site/references.json (CSL-JSON) : références admissibles du volume.

    uv run python scripts/references.py
"""

import json
from pathlib import Path

SORTIE = Path(__file__).resolve().parent.parent / "site" / "references.json"
EG = "Egypt"


def loi(id_, titre, date, note, url=None):
    r = {"id": id_, "type": "legislation", "title": titre, "jurisdiction": EG,
         "issued": {"date-parts": [list(date)]}, "note": note}
    if url:
        r["URL"] = url
    return r


def mof(id_, titre, annee, note, url=None):
    r = {"id": id_, "type": "report", "title": titre,
         "author": [{"literal": "Ministry of Finance (Egypt)"}],
         "issued": {"date-parts": [[annee]]}, "language": "ar", "note": note}
    if url:
        r["URL"] = url
    return r


MOP_PAGES = "https://www.petroleum.gov.eg/ar-eg/media-center/news/news-pages/Pages/"


def mop(id_, titre, date, url):
    """Communiqué publié sur le site du ministère du Pétrole."""
    return {"id": id_, "type": "report", "title": titre,
            "author": [{"literal": "Ministry of Petroleum and Mineral Resources (Egypt)"}],
            "issued": {"date-parts": [list(date)]}, "language": "ar",
            "note": "Statement published on the ministry's website.", "URL": url} if date else {
            "id": id_, "type": "webpage", "title": titre,
            "author": [{"literal": "Ministry of Petroleum and Mineral Resources (Egypt)"}],
            "accessed": {"date-parts": [[2026, 12, 8]]}, "language": "ar", "URL": url}


MOP_COMMUNIQUES = [
    ("mop-2019-07", "مجلس الوزراء أقر زيادة أسعار المنتجات البترولية (statement of the Ministry of Petroleum), 5 July 2019",
     (2019, 7, 5), MOP_PAGES + "mop_05072019_1.aspx"),
    ("mop-comite-2020-04", "اقرار الاسعار الجديدة للمنتجات البترولية (statement of the automatic pricing committee), 10 April 2020",
     (2020, 4, 10), MOP_PAGES + "mop_10042020_4.aspx"),
    ("mop-comite-2021-07", "بيان صحفى بشأن قرار لجنة التسعير التلقائى للمنتجات البترولية (committee statement), 23 July 2021",
     (2021, 7, 23), MOP_PAGES + "mop_23072021_01.aspx"),
    ("mop-comite-2021-10", "بشأن قرار لجنة التسعير التلقائى للمنتجات البترولية (committee statement), 8 October 2021",
     (2021, 10, 8), MOP_PAGES + "mop_08102021_01.aspx"),
    ("mop-comite-2022-02", "بشأن قرار لجنة التسعير التلقائى للمنتجات البترولية (committee statement), 4 February 2022",
     (2022, 2, 4), MOP_PAGES + "mop-04022022-01.aspx"),
    ("mop-comite-2022-04", "بشأن قرار لجنة التسعير التلقائى للمنتجات البترولية (committee statement), 15 April 2022",
     (2022, 4, 15), MOP_PAGES + "mop_15042022_01.aspx"),
    ("mop-comite-2023-11", "بيان صحفى بشأن قرار لجنة التسعير التلقائى للمنتجات البترولية (committee statement), 3 November 2023",
     (2023, 11, 3), MOP_PAGES + "mop_02032023_02.aspx"),
    ("mop-comite-2025-04", "اجتماع لجنة التسعير التلقائى للمنتجات البترولية (committee statement), 11 April 2025",
     (2025, 4, 11), MOP_PAGES + "mop_11042025_01.aspx"),
    ("mop-2025-10", "تحريك أسعار المنتجات البترولية مع تثبيت الأسعار لعام كامل كحد أدنى (statement of the Ministry of Petroleum), 17 October 2025",
     (2025, 10, 17), MOP_PAGES + "mop_17102025_1.aspx"),
    ("mop-chronologie", "ذاكرة البترول — صناعة البترول بمصر (Ministry of Petroleum chronology): entries of 31/3/2019, 3/10/2019, 10/4/2020, 8/7/2020 and 7/10/2020",
     None, "https://www.petroleum.gov.eg/ar-eg/about-ministry/petroleum-industry/Pages/petroleum-industry-development.aspx"),
]


REFS = [
    # Lois de règlement (comptes définitifs)
    loi("cd2016-17", "Final account law of the State budget, fiscal year 2016/17",
        (2018, 6, 5), "الجريدة الرسمية No. 22 bis (ج) of 5 June 2018; table 1 \"الصورة الإجمالية\"."),
    loi("cd2017-18", "Final account law of the State budget, fiscal year 2017/18",
        (2019, 4, 24), "الجريدة الرسمية No. 16 bis (ك) of 24 April 2019; table 1."),
    loi("cd2018-19", "Final account law of the State budget, fiscal year 2018/19",
        (2020, 6, 24), "الجريدة الرسمية No. 25 bis (هـ) of 24 June 2020; table 1.",
        "https://mof.gov.eg/ar/financial-data/final-account"),
    loi("loi12-2021", "Law No. 12 of 2021 approving the final account of the State budget, fiscal year 2019/20",
        (2021, 5, 31), "الجريدة الرسمية No. 21 bis (أ) of 31 May 2021; art. 1-2 and table 1."),
    loi("loi28-2022", "Law No. 28 of 2022 approving the final account of the State budget, fiscal year 2020/21",
        (2022, 5, 26), "الجريدة الرسمية No. 21 (تابع) of 26 May 2022; art. 1-4."),
    loi("loi32-2023", "Law No. 32 of 2023 approving the final account of the State budget, fiscal year 2021/22",
        (2023, 6, 19), "الجريدة الرسمية No. 24 bis (د) of 20 June 2023; art. 1-4.",
        "https://mksegypt.org/ar/laws/17367"),
    loi("loi16-2025", "Law No. 16 of 2025 approving the final account of the State budget, fiscal year 2023/24",
        (2025, 5, 13), "الجريدة الرسمية No. 19 bis (ج) of 13 May 2025; art. 1-4 and table 1 (including the 2022/23 column)."),
    loi("loi12-2026", "Law No. 12 of 2026 approving the final account of the State budget, fiscal year 2024/25",
        (2026, 6, 4), "الجريدة الرسمية No. 23 تابع (أ) of 4 June 2026; art. 1-5 and 10.",
        "https://mksegypt.org/ar/laws/24669"),
    loi("loi91-2023", "Law No. 91 of 2023 on the State budget for fiscal year 2023/24",
        (2023, 6, 30), "Text and tables 1-3 reproduced by mksegypt.org.",
        "https://mksegypt.org/ar/laws/17432"),
    # Textes des dispositifs
    loi("dec540-2015", "Prime Minister's decision No. 540 of 2015 (Takāful and Karāma programme)",
        (2015, 3, 11), "الجريدة الرسمية No. 10 مكرر (د) of 11 March 2015, p. 8-12; in force the day after its publication.",
        "https://manshurat.org/node/9318"),
    loi("dec1160-2014", "Prime Minister's decision No. 1160 of 2014 setting the selling price of gasoline",
        (2014, 7, 3), "الجريدة الرسمية No. 27 (تابع) of 3 July 2014, p. 5-6; in force on 5 July 2014.",
        "https://www.petroleum.gov.eg/ar-eg/investment/rules-decisions/Pages/pricing-rules.aspx"),
    loi("dec1435-2017", "Prime Minister's decision No. 1435 of 2017 raising fuel prices",
        (2017, 6, 28), "الجريدة الرسمية No. 25 مكرر of 28 June 2017, p. 3-4; in force on 29 June 2017.",
        "https://www.petroleum.gov.eg/ar-eg/investment/rules-decisions/Pages/pricing-rules.aspx"),
    loi("dec1130-2018", "Prime Minister's decision No. 1130 of 2018 setting the selling price of petroleum products",
        (2018, 6, 13), "الجريدة الرسمية No. 23 مكرر (هـ) of 13 June 2018, p. 3-4; in force on 16 June 2018.",
        "https://manshurat.org/node/44896"),
    loi("dec2764-2018", "Prime Minister's decision No. 2764 of 2018 (committee monitoring the automatic pricing mechanism for petroleum products)",
        (2018, 12, 30), "الجريدة الرسمية No. 52 مكرر (أ) of 30 December 2018, p. 2-3.",
        "https://manshurat.org/node/48199"),
    # Carburants après 2019 : décisions du ministre du Pétrole (الوقائع المصرية, dépôt du SIS)
    loi("decp315-2023", "Decision of the Minister of Petroleum No. 315 of 2023 setting the price of kerosene and diesel",
        (2023, 5, 3), "الوقائع المصرية No. 98 تابع (د) of 3 May 2023; in force on 4 May 2023.",
        "https://mediadr.sis.gov.eg/handle/123456789/26915"),
    loi("decp282-2024", "Decision of the Minister of Petroleum No. 282 of 2024 setting the selling price of petroleum products",
        (2024, 3, 21), "الوقائع المصرية No. 68 تابع (أ) of 21 March 2024; in force on 22 March 2024.",
        "https://mediadr.sis.gov.eg/handle/123456789/56592"),
    loi("decp1595-2024", "Decision of the Minister of Petroleum No. 1595 of 2024 setting the selling price of petroleum products",
        (2024, 7, 24), "الوقائع المصرية No. 159 تابع (أ) of 24 July 2024; in force on 25 July 2024.",
        "https://mediadr.sis.gov.eg/handle/123456789/70968"),
    loi("decp1760-2024", "Decision of the Minister of Petroleum No. 1760 of 2024 setting the selling price of petroleum products",
        (2024, 10, 17), "الوقائع المصرية No. 229 (تابع) of 17 October 2024; in force on 18 October 2024.",
        "https://mediadr.sis.gov.eg/handle/123456789/75665"),
    loi("decp244-2026", "Decision of the Minister of Petroleum No. 244 of 2026 setting the selling price of petroleum products",
        (2026, 3, 9), "الوقائع المصرية No. 57 (تابع) of 10 March 2026; in force on 10 March 2026.",
        "https://mediadr.sis.gov.eg/handle/123456789/122933"),
    {"id": "mop-comite-2022-07", "type": "report",
     "title": "بشأن قرار لجنة التسعير التلقائي للمنتجات البترولية (statement of the automatic pricing committee), 13 July 2022",
     "author": [{"literal": "Ministry of Petroleum and Mineral Resources (Egypt)"}],
     "issued": {"date-parts": [[2022, 7, 13]]}, "language": "ar",
     "note": "Statement distributed by the State Information Service (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/5332"},
    {"id": "mop-comite-2023-03", "type": "report",
     "title": "بيان صحفى بشأن قرار لجنة التسعير التلقائي للمنتجات البترولية (statement of the automatic pricing committee), 1 March 2023",
     "author": [{"literal": "Ministry of Petroleum and Mineral Resources (Egypt)"}],
     "issued": {"date-parts": [[2023, 3, 1]]}, "language": "ar",
     "note": "Statement distributed by the State Information Service (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/21280"},
    *[mop(id_, titre, date, url) for id_, titre, date, url in MOP_COMMUNIQUES],
    {"id": "cm-electricite-2023-08", "type": "report",
     "title": "مجلس الوزراء يوافق على استصدار قرار بتثبيت أسعار بيع الكهرباء المطبقة حالياً حتى أول يناير 2024 (statement of the Council of Ministers), 17 August 2023",
     "author": [{"literal": "Council of Ministers (Egypt)"}],
     "issued": {"date-parts": [[2023, 8, 17]]}, "language": "ar",
     "note": "Statement distributed by the State Information Service (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/34693"},
    {"id": "moere-2026-04", "type": "report",
     "title": "زيادة أسعار بعض شرائح استهلاك الكهرباء التجاري والمنزلي (statement of the Ministry of Electricity), 4 April 2026",
     "author": [{"literal": "Ministry of Electricity and Renewable Energy (Egypt)"}],
     "issued": {"date-parts": [[2026, 4, 4]]}, "language": "ar",
     "note": "Statement distributed by the State Information Service (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/128175"},
    {"id": "moere-2026-08", "type": "report",
     "title": "تثبيت اسعار الكهرباء للشريحة الأولى وتعريفة محاسبية جديدة لباقي شرائح الاستخدامات المنزلية (statement of the Ministry of Electricity), 2 August 2026",
     "author": [{"literal": "Ministry of Electricity and Renewable Energy (Egypt)"}],
     "issued": {"date-parts": [[2026, 8, 2]]}, "language": "ar",
     "note": "Statement distributed by the State Information Service (SIS).",
     "URL": "https://mediadr.sis.gov.eg/handle/123456789/132446"},
    # Électricité : fac-similés diffusés par le régulateur (EgyptERA)
    loi("dec1257-2014", "Prime Minister's decision No. 1257 of 2014 (gradual increase in electricity prices over five years)",
        (2014, 7, 17), "الجريدة الرسمية No. 29 (تابع) of 17 July 2014, p. 2-7; art. 1 and annexed tables (2014/15 to 2018/19).",
        "https://egyptera.org/ar/Download/pdf/2014-2015.PDF"),
    loi("dec2259-2015", "Prime Minister's decision No. 2259 of 2015 amending electricity prices for 2015/16",
        (2015, 8, 18), "الجريدة الرسمية No. 33 مكرر (ج) of 19 August 2015; in force from 1 July 2015.",
        "https://egyptera.org/ar/Download/pdf/2015-2016.PDF"),
    loi("decelec-2016", "Decision of the Minister of Electricity and Renewable Energy No. 436 of 2016 (2016/17 tariffs)",
        (2016, 8, 8), "Signed original of 8 August 2016; in force from 1 July 2016.",
        "https://egyptera.org/ar/Download/pdf/2016-2017.PDF"),
    loi("decelec312-2017", "Decision of the Minister of Electricity No. 312 of 2017 (2017/18 tariffs)",
        (2017, 7, 10), "الوقائع المصرية No. 155 (تابع) of 10 July 2017, annex 1.",
        "https://egyptera.org/ar/Download/pdf/2017-2018.pdf"),
    loi("decelec157-2018", "Decision of the Minister of Electricity No. 157 of 2018 (2018/19 tariffs)",
        (2018, 6, 12), "الوقائع المصرية No. 135 (تابع) of 12 June 2018, annex 1.",
        "https://egyptera.org/ar/Download/pdf/ElecNewTariff2018.PDF"),
    loi("decelec111-2019", "Decision of the Minister of Electricity No. 111 of 2019 (2019/20 tariffs)",
        (2019, 5, 21), "الوقائع المصرية No. 116 تابع (أ) of 21 May 2019, annexes 1 and 2.",
        "https://egyptera.org/ar/Download/pdf/ElecNewTariff2019.PDF"),
    loi("decelec100-2020", "Decision of the Minister of Electricity No. 100 of 2020 (2020/21 to 2024/25 tariffs)",
        (2020, 6, 9), "الوقائع المصرية No. 130 (تابع) of 9 June 2020.",
        "https://egyptera.org/ar/download/pdf/2020_2025.pdf"),
    loi("decelec207-2023", "Decision of the Minister of Electricity No. 207 of 2023 (postponement of the 2023/24 schedule)",
        (2023, 8, 17), "الوقائع المصرية No. 180 تابع (أ) of 17 August 2023; art. 1.",
        "https://egyptera.org/ar/download/Tarrifdesision.pdf"),
    loi("loi87-2015", "Decree-law No. 87 of 2015 promulgating the Electricity Law",
        (2015, 7, 8), "الجريدة الرسمية No. 27 مكرر (ج) of 8 July 2015.",
        "https://egyptera.org/ar/SidePages/img/works/pdf/SitePDF/law2015.pdf"),
    {"id": "egyptera-tarif-2024", "type": "webpage",
     "title": "تعريفة بيع الكهرباء (electricity selling tariffs), January and August 2024",
     "author": [{"literal": "Egyptian Electric Utility and Consumer Protection Regulatory Agency (EgyptERA)"}],
     "issued": {"date-parts": [[2024]]}, "accessed": {"date-parts": [[2026, 12, 8]]}, "language": "ar",
     "note": "Pages Tarrif2024N.aspx (from 1/1/2024 to 31/7/2024) and TarrifAug2024.aspx (from August 2024 consumption).",
     "URL": "https://egyptera.org/ar/TarrifAug2024.aspx"},
    loi("loi12-2025", "Law No. 12 of 2025 on social security (الضمان الاجتماعي)",
        (2025, 4, 3), "الجريدة الرسمية No. 14 (تابع) of 3 April 2025; repeals Law No. 137 of 2010."),
    loi("loi91-2005", "Law No. 91 of 2005 on income tax",
        (2005,), "Implementing regulations: decree No. 991 of 2005.",
        "https://www.wipo.int/wipolex/en/legislation/details/19870"),
    loi("loi151-2026", "Law No. 151 of 2026 amending certain provisions of the Income Tax Law",
        (2026, 7, 28), "In force the day after its publication.", "https://lawhub.info/eg/?p=19390"),
    loi("loi67-2016", "Law No. 67 of 2016 on value added tax",
        (2016, 9, 7), "الجريدة الرسمية No. 35 مكرر (ج) of 7 September 2016; in force on 8 September 2016. "
        "Text published by the Egyptian Tax Authority (ETA).",
        "https://eta.gov.eg/sites/default/files/2024-03/vat-law_no.67-2016.pdf"),
    # Impôt sur le revenu : textes modifiant l'art. 8 de la loi 91/2005 (registre sources-mena)
    loi("dl51-2011", "Decree-law No. 51 of 2011 (State budget 2011/12), art. 12 amending the Income Tax Law",
        (2011, 6, 28), "الجريدة الرسمية No. 25 مكرر (ب) of 28 June 2011, p. 29-30.",
        "https://manshurat.org/node/10800"),
    loi("dl101-2012", "Decree-law No. 101 of 2012 amending the Income Tax Law",
        (2012, 12, 6), "الجريدة الرسمية No. 49 تابع (أ) of 6 December 2012, p. 4-5.",
        "https://manshurat.org/node/8114"),
    loi("loi11-2013", "Law No. 11 of 2013 amending the Income Tax Law",
        (2013, 5, 18), "الجريدة الرسمية No. 20 مكرر of 18 May 2013, p. 2-3.",
        "https://manshurat.org/node/9134"),
    loi("dl44-2014", "Decree-law No. 44 of 2014 imposing a temporary additional income tax",
        (2014, 6, 4), "الجريدة الرسمية No. 22 مكرر (ج) of 4 June 2014, p. 2.",
        "https://manshurat.org/node/10316"),
    loi("loi82-2017", "Law No. 82 of 2017 amending the Income Tax Law",
        (2017, 6, 21), "الجريدة الرسمية No. 24 مكرر (ج) of 21 June 2017, p. 12-13.",
        "https://manshurat.org/node/20864"),
    loi("loi97-2018", "Law No. 97 of 2018 amending the Income Tax Law",
        (2018, 6, 23), "الجريدة الرسمية No. 25 مكرر of 23 June 2018, p. 5-6.",
        "https://manshurat.org/node/31519"),
    loi("loi26-2020", "Law No. 26 of 2020 amending the Income Tax Law",
        (2020, 5, 7), "الجريدة الرسمية No. 19 تابع of 7 May 2020, p. 10-12.",
        "https://manshurat.org/node/66856"),
    loi("loi30-2023", "Law No. 30 of 2023 amending the Income Tax Law",
        (2023, 6, 15), "الجريدة الرسمية No. 24 تابع of 15 June 2023, p. 6-7 and 21. Official electronic version published by the Egyptian Tax Authority.",
        "https://eta.gov.eg/sites/default/files/2024-03/law_no.30-2023.pdf"),
    loi("loi175-2023", "Law No. 175 of 2023 amending the Income Tax Law",
        (2023, 10, 30), "الجريدة الرسمية No. 43 مكرر (ج) of 30 October 2023, p. 2-3.",
        "https://manshurat.org/content/tdyl-bd-hkm-qnwn-ldryb-l-ldkhl-blqnwn-rqm-175-lsn-2023"),
    loi("loi7-2024", "Law No. 7 of 2024 amending the Income Tax Law",
        (2024, 2, 21), "الجريدة الرسمية No. 7 مكرر (أ) of 21 February 2024, p. 3-4. Read in a reproduction.",
        "https://manshurat.org/content/tdyl-bd-hkm-qnwn-ldryb-l-ldkhl-blqnwn-rqm-7-lsn-2024"),
    # TVA : impôt général sur les ventes et modifications de la loi 67/2016
    loi("loi11-1991", "Law No. 11 of 1991 on the general sales tax",
        (1991, 5, 2), "الجريدة الرسمية No. 18 تابع (أ) of 2 May 1991. Read in the Amiriya compilation of 2009."),
    loi("loi208-2017", "Law No. 208 of 2017 amending the value added tax law",
        (2017, 11, 23), "الجريدة الرسمية No. 47 تابع of 23 November 2017, p. 2-3; in force the next day. "
        "Facsimile published by the Egyptian Tax Authority.",
        "https://eta.gov.eg/sites/default/files/2024-03/vat-law_no.208-2017.pdf"),
    loi("loi13-2020", "Law No. 13 of 2020 amending the value added tax law",
        (2020, 2, 24), "الجريدة الرسمية No. 8 مكرر (ب) of 24 February 2020, p. 2-4; in force the next day. "
        "Facsimile published by the Egyptian Tax Authority.",
        "https://eta.gov.eg/sites/default/files/2024-03/vat-law_no.13-2020.pdf"),
    loi("loi3-2022", "Law No. 3 of 2022 amending the value added tax and stamp duty laws",
        (2022, 1, 26), "الجريدة الرسمية No. 3 مكرر (هـ) of 26 January 2022; in force the next day.",
        "https://manshurat.org/content/tdyl-bd-hkm-qnwny-ldryb-l-lqym-lmdf-wdryb-ldmg-blqnwn-rqm-3-lsn-2022"),
    loi("loi177-2023", "Law No. 177 of 2023 amending the value added tax law",
        (2023, 11, 4), "الجريدة الرسمية No. 44 مكرر (أ) of 4 November 2023; in force on 5 November 2023.",
        "https://manshurat.org/content/tdyl-bd-hkm-qnwn-ldryb-l-lqym-lmdf-blqnwn-177-lsn-2023"),
    loi("loi157-2025", "Law No. 157 of 2025 amending the value added tax law",
        (2025, 7, 17), "الجريدة الرسمية No. 29 تابع of 17 July 2025; in force the next day.",
        "https://eta.gov.eg/sites/default/files/2025-07/vat-law_no.157.of_.2025.pdf"),
    loi("loi149-2026", "Law No. 149 of 2026 amending the value added tax law",
        (2026, 7, 28), "الجريدة الرسمية No. 30 مكرر (أ) of 28 July 2026; in force the next day; "
        "corrigendum in No. 32 مكرر of 8 August 2026.",
        "https://eta.gov.eg/sites/default/files/2026-08/law.no_.149.of_.2026.pdf"),
    loi("arr417-2025", "Minister of Finance decision No. 417 of 2025 amending the implementing regulations "
        "of the value added tax law (decision No. 66 of 2017)", (2025, 10, 23),
        "الوقائع المصرية No. 237 تابع (ج) of 23 October 2025; in force the next day. Signed copy "
        "published by the Egyptian Tax Authority.",
        "https://eta.gov.eg/sites/default/files/2025-12/mof.decision.no_.417.of_.2025.pdf"),
    loi("loi206-2020", "Law No. 206 of 2020 on unified tax procedures", (2020,), ""),
    loi("loi148-2019", "Law No. 148 of 2019 on social insurance and pensions",
        (2019, 8, 19), "الجريدة الرسمية No. 33 bis (أ) of 19 August 2019.",
        "https://manshurat.org/node/61247"),
    loi("dec2437-2021", "Prime Minister's decree No. 2437 of 2021 issuing the implementing regulations of the "
        "Social Insurance and Pensions Law", (2021, 9, 28), "الجريدة الرسمية No. 38 مكرر (ب) of 28 September 2021.",
        "https://manshurat.org/node/74436"),
    loi("loi8-2024", "Law No. 8 of 2024 amending the Social Insurance and Pensions Law",
        (2024, 2, 21), "الجريدة الرسمية No. 7 مكرر (أ) of 21 February 2024, p. 5. Read in a reproduction.",
        "https://manshurat.org/content/tdyl-bd-hkm-qnwn-ltmynt-ljtmy-wlmsht-blqnwn-rqm-8-lsn-2024"),
    loi("loi2-2018", "Law No. 2 of 2018 on the comprehensive health insurance system",
        (2018, 1, 11), "الجريدة الرسمية No. 2 تابع (ب) of 11 January 2018.",
        "https://manshurat.org/node/22914"),
    loi("dec909-2018", "Prime Minister's decree No. 909 of 2018 issuing the implementing regulations of the "
        "Comprehensive Health Insurance Law", (2018, 5, 8), "الجريدة الرسمية No. 18 مكرر (أ) of 8 May 2018.",
        "https://manshurat.org/node/44092"),
    *[{"id": f"nosi-bornes-{a}", "type": "webpage",
       "title": f"Minimum and maximum contribution wage from 1 January {a} (notice of the Authority)",
       "author": [{"literal": "National Organization for Social Insurance (Egypt)"}],
       "issued": {"date-parts": [d]}, "accessed": {"date-parts": [[2026, 12, 9]]}, "language": "ar",
       "URL": u}
      for a, d, u in [
          (2022, [2022, 1, 4], "https://www.nosi.gov.eg/ar/News/Pages/4-1-2022.aspx"),
          (2024, [2023, 12, 17], "https://www.nosi.gov.eg/ar/News/Pages/2023-12-17.aspx"),
          (2026, [2025, 11, 30], "https://www.nosi.gov.eg/ar/News/Pages/2025-11-30.aspx")]],
    # Documents budgétaires
    {"id": "worldbank-p145699", "type": "report",
     "title": "Strengthening Social Safety Net Project (P145699): audited financial statements, 2014/15-2023/24",
     "author": [{"literal": "World Bank"}], "issued": {"date-parts": [[2024]]},
     "note": "Audited \"Fund Accountability Statement\" of the Takāful and Karāma programme.",
     "URL": "https://documents.worldbank.org/en/publication/documents-reports/documentlist?projectid_s=P145699"},
    {"id": "worldbank-icr2024", "type": "report",
     "title": "Strengthening Social Safety Net Project: Implementation Completion and Results Report",
     "author": [{"literal": "World Bank"}], "issued": {"date-parts": [[2024]]}},
    {"id": "ari2025", "type": "report", "title": "Egypt's Takaful and Karama Program",
     "author": [{"literal": "Arab Reform Initiative"}], "issued": {"date-parts": [[2025, 4]]},
     "URL": "https://www.arab-reform.net/wp-content/uploads/2025/04/Egypts-Takaful-and-Karama-program.pdf"},
]
for annee in [2016, 2022, 2023, 2024]:
    REFS.append({"id": f"capmas-services-sociaux-{annee}", "type": "report",
                 "title": f"النشرة السنوية لإحصاءات الخدمات الاجتماعية {annee} (annual bulletin of social services statistics)",
                 "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[annee]]},
                 "language": "ar", "URL": "https://www.capmas.gov.eg/"})
for mois, num, url in [
        ("2019-12", "December 2019", "https://metadata.capmas.gov.eg/"),
        ("2020-07", "July 2020", "https://metadata.capmas.gov.eg/"),
        ("2025-12", "December 2025", "https://www.capmas.gov.eg:8080/api/Publication/SearchPublicationDetail?PublicationId=32&Year=2025")]:
    a, m = (int(x) for x in mois.split("-"))
    REFS.append({"id": f"capmas-ipc-{mois}", "type": "report",
                 "title": f"Monthly bulletin of the consumer price index, {num}",
                 "language": "ar" if mois == "2025-12" else "en",
                 "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[a, m]]},
                 "note": "Table \"Urban Egypt (Fiscal years)\", fiscal-year indices and inflation rates (base 2018/19 = 100)"
                         + ("; annex 5 \"Inflation Rates Series\"." if mois == "2025-12" else "."),
                 "URL": url})
for annee, tab in [(2021, "18-2"), (2024, "17-2")]:
    REFS.append({"id": f"capmas-annuaire-{annee}", "type": "report",
                 "title": f"الكتاب الإحصائي السنوي {annee} (statistical yearbook {annee})",
                 "author": [{"literal": "CAPMAS"}], "issued": {"date-parts": [[annee]]},
                 "language": "ar",
                 "note": f"National accounts chapter, table {tab} \"الموارد والاستخدامات الكلية للاقتصاد المصري\" "
                         "(GDP at market prices, current prices), based on the Ministry of Planning.",
                 "URL": f"https://www.capmas.gov.eg:8080/api/Publication/SearchPublicationDetail?PublicationId=166&Year={annee}"})
for ex, page, url in [
        ("2023/24", 10, "https://mped.gov.eg/adminpanel/sharedFiles/GDP__Note_Eng-2_0ef.pdf"),
        ("2024/25", 18, "https://mped.gov.eg/adminpanel/sharedFiles/%5BGDP_Note_Q4_FY24-25%5D_English_version_-_30_Sept._f39.pdf")]:
    a = 2000 + int(ex[2:4]) + 1
    REFS.append({"id": f"mped-pib-{ex.replace('/', '-')}", "type": "report",
                 "title": f"GDP Note, Q4 and fiscal year {ex}",
                 "author": [{"literal": "Ministry of Planning, Economic Development and International Cooperation (Egypt)"}],
                 "issued": {"date-parts": [[a]]}, "language": "en",
                 "note": f"Table 3 \"GDP at market prices\", fiscal year {ex}, current prices (PDF p. {page}); preliminary estimate.",
                 "URL": url})
for debut in range(2015, 2027):
    ex = f"{debut}/{str(debut + 1)[2:]}"
    REFS.append(mof(f"bayan{debut}", f"البيان المالي عن مشروع الموازنة العامة للدولة {ex} (budget financial statement {ex})",
                    debut, "Table \"الدعم والمنح والمزايا الاجتماعية\"; section \"مخصصات الأمان الاجتماعي\".",
                    "https://mof.gov.eg/ar/financial-data/citizens-budget"))

SORTIE.write_text(json.dumps(REFS, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(REFS), "références →", SORTIE.relative_to(SORTIE.parent.parent))
