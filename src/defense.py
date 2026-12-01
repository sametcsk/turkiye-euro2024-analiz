"""Savunma ve pres analizi.

Tanımlar (koordinatlar savunan takımın hücum yönüne göre; x=120 rakip kale):
  - Top kazanımı (topa sahip olunan savunma aksiyonu):
      * Ball Recovery (recovery_failure olmayanlar)
      * Interception, sonucu 'Won' veya 'Success In Play'
      * Tackle (Duel), sonucu 'Won' veya 'Success In Play'
    'Success Out' hariç: müdahale başarılı ama top oyun dışına çıkar, sahip olunmaz.
  - Pres: 'Pressure' olayları (topa sahip rakibe yakın mesafeden baskı).
  - Üçte birlik bölgeler: savunma x<40, orta 40<=x<80, hücum x>=80.
  - PPDA (Passes Per Defensive Action):
      rakibin kendi sahasının %60'ındaki akan oyun pasları
      / savunan takımın aynı bölgedeki (x >= 48) savunma aksiyonları.
    Savunma aksiyonu: tüm Tackle girişimleri, tüm Interception girişimleri,
    yapılan fauller (Foul Committed) ve 'Dribbled Past' (geçilen mücadele).
    Düşük PPDA = rakip daha az pasla topu kaybediyor = daha yoğun pres.
"""
import pandas as pd

from src.config import TEAM
from src.data_loader import load_events, load_team_matches
from src.passing import SET_PIECE_TYPES

SUCCESS = {"Won", "Success In Play"}
PPDA_LINE = 0.4 * 120  # 48: rakibin kendi sahasının %60'ı = savunan takım için x >= 48
THIRD_EDGES = [0, 40, 80, 120]
THIRD_LABELS = ["Savunma", "Orta", "Hücum"]


def _xy(df):
    return df.assign(x=df["location"].str[0], y=df["location"].str[1])


def recoveries(events: pd.DataFrame, team: str = TEAM) -> pd.DataFrame:
    t = events[events["team"] == team]
    rec = t[(t["type"] == "Ball Recovery") & ~t["ball_recovery_recovery_failure"].eq(True)]
    itc = t[(t["type"] == "Interception") & t["interception_outcome"].isin(SUCCESS)]
    tck = t[(t["type"] == "Duel") & t["duel_type"].eq("Tackle") & t["duel_outcome"].isin(SUCCESS)]
    return _xy(pd.concat([rec, itc, tck]))


def pressures(events: pd.DataFrame, team: str = TEAM) -> pd.DataFrame:
    return _xy(events[(events["team"] == team) & (events["type"] == "Pressure")])


def ppda(events: pd.DataFrame, defending: str) -> dict:
    opp = events[(events["team"] != defending) & events["team"].notna()]
    opp_passes = _xy(opp[(opp["type"] == "Pass") & ~opp["pass_type"].isin(SET_PIECE_TYPES)])
    # Rakip koordinatında kendi sahasının %60'ı: x < 72
    n_pass = int((opp_passes["x"] < 120 - PPDA_LINE).sum())
    d = events[events["team"] == defending]
    is_def = ((d["type"] == "Duel") & d["duel_type"].eq("Tackle")) | d["type"].isin(
        ["Interception", "Foul Committed", "Dribbled Past"])
    acts = _xy(d[is_def])
    n_def = int((acts["x"] >= PPDA_LINE).sum())
    return {"opp_passes": n_pass, "def_actions": n_def, "ppda": n_pass / n_def}


def third_share(x: pd.Series) -> pd.Series:
    t = pd.cut(x, THIRD_EDGES, labels=THIRD_LABELS, right=False, include_lowest=True)
    return t.value_counts(normalize=True).reindex(THIRD_LABELS)


def match_defense_summary(team: str = TEAM) -> pd.DataFrame:
    rows = []
    for _, m in load_team_matches(team).iterrows():
        ev = load_events(m["match_id"])
        pr, rc = pressures(ev, team), recoveries(ev, team)
        own, opp = ppda(ev, team), ppda(ev, m["opponent"])
        rows.append({
            "opponent": m["opponent"],
            "pressures": len(pr),
            "press_avg_x": pr["x"].mean(),
            "press_att_third": third_share(pr["x"])["Hücum"],
            "counterpress": int(pr["counterpress"].eq(True).sum()),
            "recoveries": len(rc),
            "rec_avg_x": rc["x"].mean(),
            "rec_att_third": third_share(rc["x"])["Hücum"],
            "ppda": own["ppda"],
            "ppda_passes": own["opp_passes"],
            "ppda_actions": own["def_actions"],
            "opp_ppda": opp["ppda"],
        })
    return pd.DataFrame(rows)


def all_actions(team: str = TEAM):
    """Turnuva boyunca takımın tüm pres ve top kazanımı olayları."""
    ids = load_team_matches(team)["match_id"]
    pr = pd.concat([pressures(load_events(i), team) for i in ids], ignore_index=True)
    rc = pd.concat([recoveries(load_events(i), team) for i in ids], ignore_index=True)
    return pr, rc
