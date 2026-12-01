"""Şut haritası için bölge tanımları ve bölge bazlı özetler.

StatsBomb sahası 120x80 birimdir; her takımın olayları kendi hücum yönünde
(x=120'ye doğru) kaydedilir. Bölgeler sahanın resmi çizgileridir:
  - Altı pas:       x >= 114 ve 30 <= y <= 50
  - Ceza sahası:    x >= 102 ve 18 <= y <= 62 (altı pas hariç)
  - Ceza sahası dışı: geri kalan her yer
"""
import numpy as np
import pandas as pd

ZONE_ORDER = ["Altı pas", "Ceza sahası (altı pas hariç)", "Ceza sahası dışı"]


def shot_zone(x: pd.Series, y: pd.Series) -> pd.Series:
    six = (x >= 114) & y.between(30, 50)
    box = (x >= 102) & y.between(18, 62)
    return pd.Series(np.select([six, box], ZONE_ORDER[:2], ZONE_ORDER[2]), index=x.index)


def zone_summary(shots: pd.DataFrame) -> pd.DataFrame:
    """Bölge başına şut, gol, toplam xG, şut başına xG ve şut payı."""
    s = shots.assign(zone=shot_zone(shots["x"], shots["y"]))
    g = s.groupby("zone").agg(shots=("xg", "size"), goals=("is_goal", "sum"),
                              xg=("xg", "sum"), xg_per_shot=("xg", "mean"))
    g = g.reindex(ZONE_ORDER).fillna(0)
    g["share_of_shots"] = g["shots"] / g["shots"].sum()
    g.loc["Toplam"] = [g["shots"].sum(), g["goals"].sum(), g["xg"].sum(),
                       s["xg"].mean(), 1.0]
    g[["shots", "goals"]] = g[["shots", "goals"]].astype(int)
    return g


def body_part_summary(shots: pd.DataFrame) -> pd.DataFrame:
    """Vücut bölümüne göre şut sayısı ve xG (kafa vs ayak)."""
    bp = shots["shot_body_part"].where(shots["shot_body_part"] == "Head", "Ayak/diğer")
    bp = bp.replace("Head", "Kafa")
    return shots.groupby(bp).agg(shots=("xg", "size"), goals=("is_goal", "sum"),
                                 xg=("xg", "sum"), xg_per_shot=("xg", "mean"))
