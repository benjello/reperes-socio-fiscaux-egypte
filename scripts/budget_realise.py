"""Grandes masses du budget de l'État réalisé (EGP), lues dans les lois de règlement.

Chaque valeur est recopiée du registre de sources-mena (entrée « Ministère des Finances —
budgets », tableau 1 « الصورة الإجمالية » ou articles 1-4 des lois de règlement) ; le script
vérifie les sommes publiées et écrit data/series/budget-realise.csv. Aucune valeur calculée
n'est écrite, sauf les contrôles affichés.

    uv run python scripts/budget_realise.py
"""

import csv
from pathlib import Path

SORTIE = Path(__file__).resolve().parent.parent / "data" / "series" / "budget-realise.csv"

# exercice : (recettes, impôts, dons, autres recettes,
#             dépenses, salaires, biens et services, intérêts, chapitre 4, autres, investissements,
#             source)
DONNEES = {
    "2015/16": (491_487_975_969, 352_314_847_918, 3_542_789_393, 135_630_338_658,
                817_843_694_611, 213_721_163_846, 35_662_173_202, 243_635_422_261,
                201_023_963_871, 54_551_093_982, 69_249_877_449,
                "compte définitif 2016/17, colonne de l'exercice précédent (JO n° 22 bis (ج), 5/6/2018)"),
    "2016/17": (659_183_966_243, 462_007_156_249, 17_682_878_381, 179_493_931_613,
                1_031_940_897_566, 225_512_556_995, 42_450_118_687, 316_601_531_211,
                276_718_674_523, 61_516_770_214, 109_141_245_936,
                "comptes définitifs 2016/17 et 2017/18 (JO n° 22 bis (ج), 5/6/2018 ; n° 16 bis (ك), 24/4/2019)"),
    "2017/18": (821_134_519_391, 629_301_918_376, 3_193_847_164, 188_638_753_851,
                1_244_407_785_695, 240_053_952_856, 53_088_101_167, 437_448_228_729,
                329_379_246_815, 74_758_332_264, 109_679_923_864,
                "comptes définitifs 2017/18 et 2018/19 (JO n° 16 bis (ك), 24/4/2019 ; n° 25 bis (هـ), 24/6/2020)"),
    "2018/19": (941_910_129_137, 736_120_632_516, 2_608_504_870, 203_180_991_751,
                1_369_869_874_978, 266_091_088_123, 62_365_243_537, 533_044_547_545,
                287_461_340_514, 77_565_228_735, 143_342_426_524,
                "compte définitif 2018/19 (JO n° 25 bis (هـ), 24/6/2020) ; loi 12/2021"),
    "2019/20": (975_429_002_187, 739_632_531_216, 5_262_746_626, 230_533_724_345,
                1_434_722_875_798, 288_773_136_721, 69_871_030_607, 568_420_590_909,
                229_213_825_225, 86_802_465_884, 191_641_826_452,
                "loi 12/2021 (JO n° 21 bis (أ), 31/5/2021)"),
    "2020/21": (1_108_625_220_715, 833_992_720_214, 2_954_627_266, 271_677_873_235,
                1_578_774_072_725, 318_806_371_705, 81_461_851_457, 565_497_417_249,
                263_885_821_065, 99_750_724_726, 249_371_886_523,
                "loi 28/2022 (JO n° 21 (تابع), 26/5/2022)"),
    "2021/22": (1_347_178_061_108, 991_402_497_358, 4_081_466_689, 351_694_097_061,
                1_831_022_201_528, 358_735_281_165, 99_579_623_295, 584_825_725_979,
                343_405_299_649, 114_746_173_842, 329_730_097_598,
                "loi 32/2023 (JO n° 24 bis (د), 20/6/2023)"),
    "2022/23": (1_563_921_303_193, 1_258_582_260_296, 5_431_760_185, 299_907_282_712,
                2_184_593_628_384, 412_463_431_959, 127_780_035_442, 774_202_576_786,
                454_100_862_742, 127_059_665_270, 288_987_056_185,
                "loi 16/2025, colonne de l'exercice précédent (JO n° 19 bis (ج), 13/5/2025)"),
    "2023/24": (2_543_689_588_495, 1_628_998_410_471, 11_908_526_316, 902_782_651_708,
                3_055_194_447_175, 512_694_665_444, 146_402_212_892, 1_364_088_701_649,
                573_008_121_538, 147_262_986_777, 311_737_758_875,
                "loi 16/2025 (JO n° 19 bis (ج), 13/5/2025)"),
    "2024/25": (2_644_113_381_431, 2_202_281_267_434, 16_902_793_018, 424_929_320_979,
                3_904_865_251_008, 588_055_385_197, 186_200_011_212, 1_919_097_614_629,
                645_498_789_578, 179_113_155_774, 386_900_294_618,
                "loi 12/2026 (JO n° 23 تابع (أ), 4/6/2026)"),
}
POSTES = ["recettes", "impots", "dons", "autres_recettes", "depenses", "salaires",
          "biens_services", "interets", "subventions_prestations", "autres_depenses",
          "investissements"]
# Écart propre au texte publié (somme des chapitres − total), en EGP. Aucun : l'écart de
# 10 000 EGP noté pour 2019/20 dans le registre de sources-mena était une erreur d'addition
# (somme recalculée exacte le 2026-12-08).
ECARTS_PUBLIES: dict[str, int] = {}


def main():
    lignes = []
    for ex, v in DONNEES.items():
        *nombres, source = v
        r, *rec = nombres[:4]
        d, *dep = nombres[4:]
        assert sum(rec) == r, (ex, "recettes", sum(rec) - r)
        ecart = sum(dep) - d
        assert ecart == ECARTS_PUBLIES.get(ex, 0), (ex, "dépenses", ecart)
        for poste, valeur in zip(POSTES, nombres):
            lignes.append({"exercice": ex, "poste": poste, "egp": valeur, "source": source})
    with SORTIE.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["exercice", "poste", "egp", "source"])
        w.writeheader()
        w.writerows(lignes)
    print(f"{len(lignes)} lignes, sommes contrôlées → {SORTIE.name}")


if __name__ == "__main__":
    main()
