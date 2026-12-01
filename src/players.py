"""Oyuncu katkıları: süre, 90 dakikaya normalize metrikler.

Tanımlar:
  - Oynanan süre: ilk 11 / oyuncu değişikliği / kırmızı kart (veya ikinci sarı)
    anlarından, devre uzatmaları dahil gerçek maç saatiyle hesaplanır.
  - Şut pası (key pass): sonrasında doğrudan şut çekilen pas. Şut gol olursa
    bu pas asisttir. StatsBomb'da pass_shot_assist (gol olmayan şut) veya
    pass_goal_assist (gol, yani asist) olarak işaretlidir.
  - xA (beklenen asist): şut paslarından doğan şutların xG toplamı.
  - İleri taşıyan pas (progressive pass): başarılı, akan oyun pası;
      (1) topu rakip kale merkezine (120, 40) olan uzaklığa göre en az %25
          yaklaştırır,
      (2) sahanın kendi kalemize yakın %40'ından (x < 48) başlamaz.
  - Per 90: metrik / dakika * 90. MIN_MINUTES altındaki oyuncular sıralamaya girmez.
"""
import numpy as np
import pandas as pd

from src.config import TEAM
from src.data_loader import load_events, load_team_matches
from src.passing import SET_PIECE_TYPES, display_name

MIN_MINUTES = 180
PERIOD_START = {1: 0, 2: 45, 3: 90, 4: 105}
GOAL = np.array([120.0, 40.0])
PROG_MIN_REDUCTION = 0.25
PROG_MIN_START_X = 0.4 * 120  # 48


def _elapsed_fn(events: pd.DataFrame):
    """(period, minute, second) -> maç başından geçen gerçek dakika."""
    clock = events["minute"] + events["second"] / 60
    ends = clock.groupby(events["period"]).max()
    lengths = {p: ends[p] - PERIOD_START[p] for p in ends.index if p in PERIOD_START}
    before = {p: sum(lengths[q] for q in lengths if q < p) for p in lengths}

    def elapsed(period, minute, second):
        return before[period] + (minute + second / 60 - PERIOD_START[period])
    return elapsed, sum(lengths.values())


def minutes_played(events: pd.DataFrame, team: str = TEAM) -> pd.DataFrame:
    elapsed, match_len = _elapsed_fn(events)
    t = events[events["team"] == team]
    on, off = {}, {}
    xi = t[t["type"] == "Starting XI"].iloc[0]["tactics"]["lineup"]
    for pl in xi:
        on[pl["player"]["name"]] = 0.0
    for _, s in t[t["type"] == "Substitution"].iterrows():
        tm = elapsed(s["period"], s["minute"], s["second"])
        off[s["player"]] = tm
        on[s["substitution_replacement"]] = tm
    for col in ("foul_committed_card", "bad_behaviour_card"):
        if col in t:
            reds = t[t[col].isin(["Red Card", "Second Yellow"])]
            for _, r in reds.iterrows():
                if r["player"] in on:  # yedek kulübesindeki kırmızı kart süreyi etkilemez
                    off[r["player"]] = min(off.get(r["player"], match_len),
                                           elapsed(r["period"], r["minute"], r["second"]))
    rows = [{"player": p, "minutes": off.get(p, match_len) - start} for p, start in on.items()]
    return pd.DataFrame(rows).assign(match_length=match_len)


def progressive_mask(passes: pd.DataFrame, min_reduction: float | None = None,
                     min_start_x: float | None = None) -> pd.Series:
    red = PROG_MIN_REDUCTION if min_reduction is None else min_reduction
    sx = PROG_MIN_START_X if min_start_x is None else min_start_x
    start = np.vstack(passes["location"].to_numpy())
    end = np.vstack(passes["pass_end_location"].to_numpy())[:, :2]
    d0 = np.linalg.norm(GOAL - start, axis=1)
    d1 = np.linalg.norm(GOAL - end, axis=1)
    return pd.Series((d1 <= (1 - red) * d0) & (start[:, 0] >= sx),
                     index=passes.index)


def match_player_stats(events: pd.DataFrame, team: str = TEAM, prog_kwargs: dict | None = None) -> pd.DataFrame:
    t = events[events["team"] == team]
    shots = t[(t["type"] == "Shot") & (t["period"] < 5)]
    passes = t[t["type"] == "Pass"]
    shot_assist = passes.get("pass_shot_assist", pd.Series(False, index=passes.index)).eq(True)
    goal_assist = passes.get("pass_goal_assist", pd.Series(False, index=passes.index)).eq(True)
    key = passes[shot_assist | goal_assist]
    assisted = shots.dropna(subset=["shot_key_pass_id"]).set_index("shot_key_pass_id")
    xa = key["id"].map(assisted["shot_statsbomb_xg"]).fillna(0)

    ok = passes[passes["pass_outcome"].isna() & ~passes["pass_type"].isin(SET_PIECE_TYPES)]
    prog = ok[progressive_mask(ok, **(prog_kwargs or {}))] if len(ok) else ok

    stats = pd.DataFrame({
        "shots": shots.groupby("player").size(),
        "goals": shots[shots["shot_outcome"] == "Goal"].groupby("player").size(),
        "xg": shots.groupby("player")["shot_statsbomb_xg"].sum(),
        "key_passes": key.groupby("player").size(),
        "assists": key[goal_assist[key.index]].groupby("player").size(),
        "xa": xa.groupby(key["player"]).sum(),
        "passes_completed": ok.groupby("player").size(),
        "prog_passes": prog.groupby("player").size(),
    })
    mins = minutes_played(events, team).set_index("player")
    return mins.join(stats, how="left").fillna(0)


def tournament_player_stats(team: str = TEAM, prog_kwargs: dict | None = None) -> pd.DataFrame:
    """Tüm maçlar toplamı + per 90 sütunları. prog_kwargs: hassasiyet analizi için eşikler."""
    frames = [match_player_stats(load_events(mid), team, prog_kwargs).assign(matches=1)
              for mid in load_team_matches(team)["match_id"]]
    df = pd.concat(frames).groupby(level=0).sum().drop(columns="match_length")
    count_cols = ["shots", "goals", "key_passes", "assists", "passes_completed", "prog_passes"]
    df[count_cols] = df[count_cols].astype(int)
    for c in ["xg", "key_passes", "xa", "prog_passes", "shots"]:
        df[f"{c}_p90"] = df[c] / df["minutes"] * 90
    df["display"] = df.index.map(display_name)
    df["qualified"] = df["minutes"] >= MIN_MINUTES
    return df.sort_values("minutes", ascending=False)
