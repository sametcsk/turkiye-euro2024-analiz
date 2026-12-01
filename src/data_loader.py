"""StatsBomb Open Data'dan EURO 2024 verisini çeker ve yerelde önbelleğe alır.

İlk çalıştırmada veri GitHub'dan indirilir, data/raw/ altına pickle olarak
yazılır; sonraki çalıştırmalar ağa çıkmadan önbellekten okur.
"""
import warnings

import pandas as pd
from statsbombpy import sb

from src.config import COMPETITION_ID, RAW_DIR, SEASON_ID, TEAM

# statsbombpy, kimlik bilgisi verilmediğinde açık veriyi kullandığını uyarır.
warnings.filterwarnings("ignore", message=".*credentials.*")


def _cached(name: str, fetch) -> pd.DataFrame:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    path = RAW_DIR / f"{name}.pkl"
    if path.exists():
        return pd.read_pickle(path)
    df = fetch()
    df.to_pickle(path)
    return df


def load_matches() -> pd.DataFrame:
    """Turnuvadaki tüm maçlar."""
    return _cached(
        f"matches_{COMPETITION_ID}_{SEASON_ID}",
        lambda: sb.matches(competition_id=COMPETITION_ID, season_id=SEASON_ID),
    )


def load_team_matches(team: str = TEAM) -> pd.DataFrame:
    """Takımın maçları, tarih sırasına göre; rakip ve skor sütunları eklenmiş."""
    m = load_matches()
    m = m[(m["home_team"] == team) | (m["away_team"] == team)].copy()
    is_home = m["home_team"] == team
    m["opponent"] = m["away_team"].where(is_home, m["home_team"])
    m["team_score"] = m["home_score"].where(is_home, m["away_score"])
    m["opp_score"] = m["away_score"].where(is_home, m["home_score"])
    cols = ["match_id", "match_date", "competition_stage", "home_team",
            "away_team", "home_score", "away_score", "opponent",
            "team_score", "opp_score"]
    return m.sort_values("match_date")[cols].reset_index(drop=True)


def load_events(match_id: int) -> pd.DataFrame:
    """Tek bir maçın olay (event) verisi."""
    return _cached(f"events_{match_id}", lambda: sb.events(match_id=match_id))
