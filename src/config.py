"""Proje genelinde kullanılan sabitler."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
FIG_DIR = ROOT / "figures"

COMPETITION_ID = 55   # UEFA Euro
SEASON_ID = 282       # 2024
TEAM = "Turkey"       # StatsBomb'daki takım adı
