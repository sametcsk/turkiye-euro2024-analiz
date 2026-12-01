"""Adım 4: maç maç pas ağları. Çalıştırma: python -m scripts.run_passing"""
from src import plots
from src.config import STAGE_TR, TEAM_TR
from src.data_loader import load_events, load_team_matches
from src.passing import MIN_PAIR_PASSES, build_network, display_name

# Pencereyi etkileyen, veriden doğrulanmış bağlam notları (kırmızı kartlar)
NOTES = {"Czech Republic": "Not: Çekya 20'de 10 kişi kaldı (Antonín Barák, ikinci sarı); pencerenin çoğu sayısal üstünlükle."}


def main():
    panels = []
    for _, m in load_team_matches().iterrows():
        nodes, edges, window = build_network(load_events(m["match_id"]))
        title = (f"{STAGE_TR[m['competition_stage']]} · Türkiye {m['team_score']}–"
                 f"{m['opp_score']} {TEAM_TR[m['opponent']]}")
        panels.append((nodes, edges, window, title, NOTES.get(m["opponent"])))

        total = window["total_passes"]
        print(f"\n== {title} | pencere: {window['period']}. yarı {window['minute']}:{window['second']:02d} "
              f"| {total} pas | {len(edges)} bağlantı (≥{MIN_PAIR_PASSES}) ==")
        top = nodes.head(3)
        print("En çok pas:", ", ".join(f"{r.display} {r.passes} (%{100 * r.passes / total:.0f})"
                                         for r in top.itertuples()))
        print("En güçlü bağlantılar:", ", ".join(
            f"{display_name(e.p1)}–{display_name(e.p2)} {e.passes}" for e in edges.head(3).itertuples()))
        print("Ortalama konum (x) en ileri 2:", ", ".join(
            f"{r.display} {r.x:.1f}" for r in nodes.sort_values("x", ascending=False).head(2).itertuples()))

    print("\nKaydedildi:", plots.save(plots.pass_network_grid(panels, MIN_PAIR_PASSES), "pas_aglari"))


if __name__ == "__main__":
    main()
