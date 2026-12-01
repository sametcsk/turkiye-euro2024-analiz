"""Pas ağı (passing network).

Yöntem:
  - Pencere: maç başından takımın İLK oyuncu değişikliğine kadar. Böylece ağdaki
    11 oyuncu aynı anda sahadadır; değişiklikten sonra düğümler karışır.
  - Yalnızca AKAN OYUN içindeki BAŞARILI paslar. Duran top pasları (korner,
    serbest vuruş, taç, kale vuruşu, başlama vuruşu) çıkarılır; çünkü amaç
    oyunun nasıl kurulduğunu görmek, duran top kurgularını değil.
  - Düğüm konumu: oyuncunun pas VERDİĞİ ve pas ALDIĞI noktaların ortalaması.
  - Düğüm büyüklüğü: oyuncunun pencere içinde attığı başarılı pas sayısı.
  - Kenar: iki oyuncu arasındaki toplam pas (A->B + B->A); en az
    MIN_PAIR_PASSES pas olan çiftler çizilir.
"""
import pandas as pd

from src.config import DISPLAY_NAME, TEAM
from src.data_loader import load_events

SET_PIECE_TYPES = {"Corner", "Free Kick", "Throw-in", "Goal Kick", "Kick Off"}
MIN_PAIR_PASSES = 3


def first_sub_cutoff(events: pd.DataFrame, team: str = TEAM) -> pd.Series:
    """Takımın ilk oyuncu değişikliği olayı (period, minute, second, index)."""
    subs = events[(events["team"] == team) & (events["type"] == "Substitution")]
    return subs.sort_values("index").iloc[0]


def network_passes(events: pd.DataFrame, team: str = TEAM) -> pd.DataFrame:
    """Pencere içindeki akan oyun başarılı pasları."""
    cut = first_sub_cutoff(events, team)
    p = events[(events["team"] == team) & (events["type"] == "Pass")
               & (events["index"] < cut["index"])
               & events["pass_outcome"].isna()
               & ~events["pass_type"].isin(SET_PIECE_TYPES)].copy()
    p["x"], p["y"] = p["location"].str[0], p["location"].str[1]
    p["end_x"], p["end_y"] = p["pass_end_location"].str[0], p["pass_end_location"].str[1]
    return p


def jersey_numbers(events: pd.DataFrame, team: str = TEAM) -> dict:
    xi = events[(events["type"] == "Starting XI") & (events["team"] == team)]
    return {pl["player"]["name"]: pl["jersey_number"] for pl in xi.iloc[0]["tactics"]["lineup"]}


def display_name(full: str) -> str:
    """Oyuncunun grafik/tablolarda gösterilecek isim-soyisim hali."""
    return DISPLAY_NAME.get(full, full)


def build_network(events: pd.DataFrame, team: str = TEAM):
    """(düğümler, kenarlar, pencere bilgisi) döndürür."""
    p = network_passes(events, team)
    made = p[["player", "x", "y"]]
    received = p[["pass_recipient", "end_x", "end_y"]].set_axis(["player", "x", "y"], axis=1)
    pos = pd.concat([made, received]).groupby("player")[["x", "y"]].mean()

    nodes = pos.join(p.groupby("player").size().rename("passes")).fillna({"passes": 0})
    nodes["passes"] = nodes["passes"].astype(int)
    jn = jersey_numbers(events, team)
    nodes["jersey"] = nodes.index.map(jn)
    nodes["display"] = nodes.index.map(display_name)
    nodes = nodes.sort_values("passes", ascending=False)

    pair = p.apply(lambda r: tuple(sorted((r["player"], r["pass_recipient"]))), axis=1)
    edges = pair.value_counts().rename("passes").reset_index()
    edges[["p1", "p2"]] = pd.DataFrame(edges["index"].tolist(), index=edges.index)
    edges = edges.drop(columns="index")
    edges = edges[edges["passes"] >= MIN_PAIR_PASSES].reset_index(drop=True)

    cut = first_sub_cutoff(events, team)
    window = {"period": int(cut["period"]), "minute": int(cut["minute"]),
              "second": int(cut["second"]), "total_passes": len(p),
              "sub_off": cut["player"], "sub_on": cut["substitution_replacement"]}
    return nodes, edges, window
