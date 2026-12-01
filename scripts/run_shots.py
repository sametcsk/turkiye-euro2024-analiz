"""Adım 3: şut haritaları ve bölge özetleri. Çalıştırma: python -m scripts.run_shots"""
import pandas as pd

from src import plots
from src.shots import body_part_summary, zone_summary
from src.xg import all_team_shots



def main():
    with pd.option_context("display.width", 250, "display.float_format", "{:.3f}".format):
        _main()


def _main():
    shots = all_team_shots()
    team, opp = shots[shots["is_team"]], shots[~shots["is_team"]]

    for name, s in (("TÜRKİYE", team), ("RAKİPLER (Türkiye'ye karşı)", opp)):
        print(f"\n== {name} ==")
        print(zone_summary(s).to_string())
        print(body_part_summary(s).to_string())
        print(f"Engellenen şut: {(s['shot_outcome'] == 'Blocked').sum()}  "
              f"İsabetli (gol+kurtarış): {s['shot_outcome'].isin(['Goal', 'Saved', 'Saved to Post']).sum()}")
        print("Sonuç dağılımı:", s["shot_outcome"].value_counts().to_dict())
        print("Şut tipi:", s["shot_type"].value_counts().to_dict())

    print("\nTürkiye'nin en yüksek xG'li 5 şutu:")
    print(team.nlargest(5, "xg")[["opponent", "player", "minute", "xg", "shot_outcome"]].to_string(index=False))
    print("\nTürkiye'nin gol olan şutları:")
    print(team[team["is_goal"]][["opponent", "player", "minute", "xg"]].to_string(index=False))

    print("\nKaydedildi:", plots.save(plots.shot_map_pair(team, opp), "sut_haritasi"))


if __name__ == "__main__":
    main()
