"""xG (beklenen gol) analizi.

xG: Bir şutun, geçmişteki benzer şutlara bakılarak gole dönüşme olasılığı
(0-1). StatsBomb modeli şutun mesafesini, açısını, vücut bölümünü, şut
tipini ve şut anındaki oyuncu konumlarını (freeze frame) kullanır.
"""
import numpy as np
import pandas as pd

from src.config import TEAM
from src.data_loader import load_events, load_team_matches

PENALTY_SHOOTOUT_PERIOD = 5  # seri penaltılar xG toplamına girmez


def get_shots(events: pd.DataFrame) -> pd.DataFrame:
    """Bir maçtaki tüm şutlar (seri penaltılar hariç) ve analiz için gerekli sütunlar."""
    s = events[(events["type"] == "Shot") & (events["period"] < PENALTY_SHOOTOUT_PERIOD)].copy()
    s["xg"] = s["shot_statsbomb_xg"].astype(float)
    s["is_goal"] = s["shot_outcome"] == "Goal"
    s["is_penalty"] = s["shot_type"] == "Penalty"
    s["x"] = s["location"].str[0]
    s["y"] = s["location"].str[1]
    cols = ["id", "match_id", "team", "player", "period", "minute", "second",
            "x", "y", "xg", "is_goal", "is_penalty", "shot_type",
            "shot_body_part", "shot_outcome", "shot_key_pass_id"]
    return s[cols].sort_values(["period", "minute", "second"]).reset_index(drop=True)


def own_goals(events: pd.DataFrame) -> pd.DataFrame:
    """Kendi kalesine goller ('Own Goal For' = golün yazıldığı takım)."""
    og = events[events["type"] == "Own Goal For"]
    return og[["team", "period", "minute", "second"]].reset_index(drop=True)


def all_team_shots(team: str = TEAM) -> pd.DataFrame:
    """Takımın tüm maçlarındaki her iki tarafın şutları; maç bilgisi eklenmiş."""
    frames = []
    for _, m in load_team_matches(team).iterrows():
        s = get_shots(load_events(m["match_id"]))
        s["match_id"] = m["match_id"]
        s["opponent"] = m["opponent"]
        s["is_team"] = s["team"] == team
        frames.append(s)
    return pd.concat(frames, ignore_index=True)


def outcome_probabilities(team_xg: list[float], opp_xg: list[float]) -> dict:
    """Şutları bağımsız Bernoulli denemeleri sayarak galibiyet/beraberlik/mağlubiyet olasılığı.

    Her şut, xG'si kadar olasılıkla gol olur. Bir takımın gol sayısının dağılımı
    bu olasılıkların 'Poisson-binom' dağılımıdır; konvolüsyonla tam olarak
    hesaplanır (simülasyon/rastgelelik yok).
    """
    def goal_dist(xgs):
        dist = np.array([1.0])
        for p in xgs:
            dist = np.convolve(dist, [1 - p, p])
        return dist

    t, o = goal_dist(team_xg), goal_dist(opp_xg)
    joint = np.outer(t, o)  # joint[i, j] = P(takım i, rakip j gol)
    win = np.tril(joint, -1).sum()
    draw = np.trace(joint)
    loss = np.triu(joint, 1).sum()
    return {"p_win": win, "p_draw": draw, "p_loss": loss,
            "xpts": 3 * win + draw}


def match_summary(team: str = TEAM) -> pd.DataFrame:
    """Maç başına xG, npxG, gol ve şut özet tablosu."""
    rows = []
    for _, m in load_team_matches(team).iterrows():
        ev = load_events(m["match_id"])
        s = get_shots(ev)
        og = own_goals(ev)
        t, o = s[s["team"] == team], s[s["team"] != team]
        probs = outcome_probabilities(t["xg"].tolist(), o["xg"].tolist())
        rows.append({
            "match_id": m["match_id"],
            "date": m["match_date"],
            "stage": m["competition_stage"],
            "opponent": m["opponent"],
            "goals": int(m["team_score"]),
            "goals_against": int(m["opp_score"]),
            "xg": t["xg"].sum(),
            "xga": o["xg"].sum(),
            "npxg": t.loc[~t["is_penalty"], "xg"].sum(),
            "npxga": o.loc[~o["is_penalty"], "xg"].sum(),
            "shots": len(t),
            "shots_against": len(o),
            "xg_per_shot": t["xg"].mean(),
            "xga_per_shot": o["xg"].mean(),
            "own_goals_for": int((og["team"] == team).sum()),
            "own_goals_against": int((og["team"] != team).sum()),
            "points": 3 if m["team_score"] > m["opp_score"] else int(m["team_score"] == m["opp_score"]),
            **probs,
        })
    df = pd.DataFrame(rows)
    # Kendi kalesine goller şut olmadığı için xG'de yoktur; adil kıyas için
    # "şuttan gelen gol" ayrıca gösterilir.
    df["shot_goals"] = df["goals"] - df["own_goals_for"]
    df["shot_goals_against"] = df["goals_against"] - df["own_goals_against"]
    df["goals_minus_xg"] = df["shot_goals"] - df["xg"]
    df["ga_minus_xga"] = df["shot_goals_against"] - df["xga"]
    return df
