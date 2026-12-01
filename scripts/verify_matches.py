"""Adım 1: Türkiye'nin EURO 2024 maçlarını çekip doğrular.

Çalıştırma (proje kök dizininden):  python -m scripts.verify_matches
"""
from src.config import TEAM
from src.data_loader import load_events, load_team_matches

# Kullanıcının beklediği sonuçlar: rakip -> (Türkiye golü, rakip golü)
EXPECTED = {
    "Georgia": (3, 1),
    "Portugal": (0, 3),
    "Czech Republic": (2, 1),
    "Austria": (2, 1),
    "Netherlands": (1, 2),
}


def goals_from_events(ev, team):
    """Olay verisinden gol say: şut sonucu 'Goal' + rakibin kendi kalesine golleri."""
    shots = ev[(ev["type"] == "Shot") & (ev["shot_outcome"] == "Goal")]
    own_for = ev[ev["type"] == "Own Goal For"]  # lehine kaydedilen kendi kalesine gol
    scored = (shots["team"] == team).sum() + (own_for["team"] == team).sum()
    conceded = (shots["team"] != team).sum() + (own_for["team"] != team).sum()
    return int(scored), int(conceded)


def main():
    matches = load_team_matches()
    print(f"{TEAM} maç sayısı: {len(matches)}\n")
    all_ok = len(matches) == len(EXPECTED)

    for _, m in matches.iterrows():
        ev = load_events(m["match_id"])
        ev_score = goals_from_events(ev, TEAM)
        meta_score = (int(m["team_score"]), int(m["opp_score"]))
        expected = EXPECTED.get(m["opponent"])
        ok = meta_score == ev_score == expected
        all_ok &= ok
        print(f"{m['match_date']}  {m['competition_stage']:<14} "
              f"{m['home_team']} {m['home_score']}-{m['away_score']} {m['away_team']}"
              f"  | match_id={m['match_id']}  olay={len(ev)}  "
              f"olaydan skor={ev_score[0]}-{ev_score[1]}  "
              f"{'OK' if ok else 'UYUMSUZ'}")

    print("\nSonuç:", "Tüm maçlar doğrulandı." if all_ok else "Uyumsuzluk var, kontrol et!")


if __name__ == "__main__":
    main()
