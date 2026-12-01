"""Proje genelinde kullanılan sabitler."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
FIG_DIR = ROOT / "figures"

COMPETITION_ID = 55   # UEFA Euro
SEASON_ID = 282       # 2024
TEAM = "Turkey"       # StatsBomb'daki takım adı

# Grafiklerde kullanılan Türkçe takım adları
TEAM_TR = {
    "Turkey": "Türkiye",
    "Georgia": "Gürcistan",
    "Portugal": "Portekiz",
    "Czech Republic": "Çekya",
    "Austria": "Avusturya",
    "Netherlands": "Hollanda",
}
STAGE_TR = {
    "Group Stage": "Grup",
    "Round of 16": "Son 16",
    "Quarter-finals": "Çeyrek final",
}

# Renkler (renk körlüğü testi yapıldı: kırmızı/mavi çifti geçti)
TEAM_COLOR = "#ec4647"
OPP_COLOR = "#257de0"
FIG_DPI = 300

# StatsBomb resmi tam adları kullanır; grafik ve tablolarda oyuncuların bilinen
# isim-soyisim hali gösterilir. Türkçe karakter düzeltmeleri de burada.
# Listede olmayan oyuncular StatsBomb'daki adıyla (zaten isim-soyisim) gösterilir.
DISPLAY_NAME = {
    "Fehmi Mert Günok": "Mert Günok",
    "Ferdi Erenay Kadıoğlu": "Ferdi Kadıoğlu",
    "Mehmet Zeki Çelik": "Zeki Çelik",
    "Muhammed Kerem Aktürkoğlu": "Kerem Aktürkoğlu",
    "Bertuğ Özgür Yıldırım": "Bertuğ Yıldırım",
    "Kenan Yildiz": "Kenan Yıldız",
    "Samet Akaydin": "Samet Akaydın",
}

# StatsBomb lisansı (madde 1.4) yayımlanan analizlerde StatsBomb logosunu ister.
# Logo Media Pack'ten indirilip bu yola konduğunda tüm grafiklere eklenir.
LOGO_PATH = ROOT / "assets" / "statsbomb_logo.png"
