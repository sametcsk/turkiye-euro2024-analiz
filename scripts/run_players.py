"""Adım 5: oyuncu katkıları. Çalıştırma: python -m scripts.run_players"""
import pandas as pd

from src import plots
from src.players import MIN_MINUTES, tournament_player_stats


METRICS = [("xg_p90", "xG / 90"), ("xa_p90", "xA (beklenen asist) / 90"),
           ("key_passes_p90", "Şut pası / 90"),
           ("prog_passes_p90", "İleri taşıyan pas / 90")]


def main():
    with pd.option_context("display.width", 250, "display.float_format", "{:.2f}".format):
        _main()


def _main():
    df = tournament_player_stats()
    q = df[df["qualified"]]
    print(f"Eşik: {MIN_MINUTES} dk -> {len(q)} oyuncu nitelikli\n")
    for col, label in METRICS:
        top = q.nlargest(3, col)
        print(f"{label}: " + ", ".join(f"{r.display} {getattr(r, col):.2f}" for r in top.itertuples()))

    top2 = df.nlargest(2, "key_passes")
    print(f"\nŞut pası yoğunlaşması: {' + '.join(top2['display'])} = {top2['key_passes'].sum()} / "
          f"{df['key_passes'].sum()} şut pası (%{100 * top2['key_passes'].sum() / df['key_passes'].sum():.0f})")

    print("\nEşik altında kalan ama ham katkısı dikkat çeken oyuncular:")
    low = df[~df["qualified"]]
    print(low[(low["xg"] >= 0.5) | (low["key_passes"] >= 3)][
        ["minutes", "goals", "xg", "key_passes", "xa", "prog_passes"]].to_string())

    print("\nİleri taşıyan pas hassasiyet analizi (ilk 3, per 90):")
    for red, sx in [(0.25, 48), (0.25, 0), (0.20, 48), (0.30, 48)]:
        d = tournament_player_stats(prog_kwargs={"min_reduction": red, "min_start_x": sx})
        top = d[d["qualified"]].nlargest(3, "prog_passes_p90")
        print(f"  azalma ≥%{int(red * 100)}, başlangıç x ≥ {sx}: toplam {d['prog_passes'].sum()} pas | "
              + ", ".join(f"{r.display} {r.prog_passes_p90:.2f}" for r in top.itertuples()))

    df.round(3).to_csv("outputs/oyuncu_katkilari.csv")
    print("\nKaydedildi: outputs/oyuncu_katkilari.csv")
    print("Kaydedildi:", plots.save(plots.player_bars(df, METRICS, MIN_MINUTES), "oyuncu_katkilari"))


if __name__ == "__main__":
    main()
