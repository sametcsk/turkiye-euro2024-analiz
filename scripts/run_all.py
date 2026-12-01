"""Tüm analizi baştan sona çalıştırır, figürleri üretir ve çıktıyı outputs/sonuclar.txt'ye yazar.

Çalıştırma (proje kökünden):  python -m scripts.run_all
README'deki her sayı bu dosyadaki çıktılardan alınmıştır.
"""
import contextlib
import io

import matplotlib

matplotlib.use("Agg")

from scripts import run_defense, run_passing, run_players, run_shots, run_xg, verify_matches  # noqa: E402
from src.config import ROOT  # noqa: E402

STEPS = [
    ("1. Veri doğrulama", verify_matches),
    ("2. xG analizi", run_xg),
    ("3. Şut haritası", run_shots),
    ("4. Pas ağları", run_passing),
    ("5. Oyuncu katkıları", run_players),
    ("6. Savunma ve pres", run_defense),
]


def main():
    buf = io.StringIO()
    for title, module in STEPS:
        header = f"\n{'=' * 70}\n{title}\n{'=' * 70}"
        print(header)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            module.main()
        print(out.getvalue())
        buf.write(header + "\n" + out.getvalue())
    path = ROOT / "outputs" / "sonuclar.txt"
    path.parent.mkdir(exist_ok=True)
    path.write_text(buf.getvalue().replace(str(ROOT) + "/", ""), encoding="utf-8")
    print(f"Tüm çıktılar: {path}")


if __name__ == "__main__":
    main()
