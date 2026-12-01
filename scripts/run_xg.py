"""Adım 2: maç maç xG tablosu ve grafikleri. Çalıştırma: python -m scripts.run_xg"""
import pandas as pd

from src import plots
from src.data_loader import load_events, load_team_matches
from src.xg import get_shots, match_summary, own_goals



def main():
    with pd.option_context("display.width", 250, "display.float_format", "{:.2f}".format):
        _main()


def _main():
    matches = load_team_matches()
    summary = match_summary()

    print(summary[["opponent", "goals", "goals_against", "xg", "npxg", "xga", "npxga",
                   "shots", "shots_against", "xg_per_shot", "xga_per_shot"]].to_string(index=False))
    print()
    print(summary[["opponent", "shot_goals", "xg", "goals_minus_xg",
                   "shot_goals_against", "xga", "ga_minus_xga",
                   "own_goals_for", "own_goals_against"]].to_string(index=False))
    print()
    print(summary[["opponent", "stage", "goals", "goals_against",
                   "p_win", "p_draw", "p_loss", "xpts"]].to_string(index=False))
    grp = summary[summary["stage"] == "Group Stage"]
    print(f"Grup aşaması: gerçek puan={grp['points'].sum()}  beklenen puan (xPts)={grp['xpts'].sum():.2f}")

    tot = summary[["goals", "goals_against", "shot_goals", "shot_goals_against",
                   "xg", "xga", "npxg", "npxga", "shots", "shots_against"]].sum()
    print("\nToplam (5 maç):")
    print(tot.to_string())
    print(f"Toplam xG/şut: {tot['xg'] / tot['shots']:.3f}   rakip xG/şut: {tot['xga'] / tot['shots_against']:.3f}")

    shots, ogs, ends = {}, {}, {}
    for mid in matches["match_id"]:
        ev = load_events(mid)
        shots[mid], ogs[mid] = get_shots(ev), own_goals(ev)
        t = ev["minute"] + ev["second"] / 60
        ends[mid] = t.groupby(ev["period"]).max().to_dict()

    print("\nKaydedildi:", plots.save(plots.xg_flow_grid(matches, shots, ogs, ends), "xg_akis"))
    print("Kaydedildi:", plots.save(plots.xg_vs_goals(summary), "xg_gol_karsilastirma"))


if __name__ == "__main__":
    main()
