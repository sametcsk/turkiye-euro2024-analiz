"""Adım 6: savunma ve pres. Çalıştırma: python -m scripts.run_defense"""
import pandas as pd

from src import plots
from src.defense import all_actions, match_defense_summary, third_share

pd.set_option("display.width", 250)
pd.set_option("display.float_format", "{:.2f}".format)


def main():
    s = match_defense_summary()
    print(s.to_string(index=False))
    pr, rc = all_actions()
    print(f"\nTurnuva toplamı: {len(pr)} pres, {len(rc)} top kazanımı")
    print("Pres üçte bir dağılımı:", third_share(pr["x"]).round(3).to_dict())
    print("Kazanım üçte bir dağılımı:", third_share(rc["x"]).round(3).to_dict())
    print("Kazanım tipleri:", rc["type"].replace({"Duel": "Tackle"}).value_counts().to_dict())
    tot = s[["ppda_passes", "ppda_actions"]].sum()
    print(f"Turnuva PPDA (toplam pas / toplam aksiyon): {tot['ppda_passes'] / tot['ppda_actions']:.2f}")

    print("\nKaydedildi:", plots.save(plots.defensive_heatmaps(pr, rc), "savunma_pres_isi_haritasi"))
    print("Kaydedildi:", plots.save(plots.ppda_by_match(s), "ppda_mac_mac"))


if __name__ == "__main__":
    main()
