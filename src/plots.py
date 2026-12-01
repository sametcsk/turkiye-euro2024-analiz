"""Grafik fonksiyonları. Hepsi figures/ altına yüksek çözünürlüklü PNG yazar."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.config import FIG_DIR, FIG_DPI, OPP_COLOR, STAGE_TR, TEAM, TEAM_COLOR, TEAM_TR

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#999999",
    "axes.labelcolor": "#444444",
    "xtick.color": "#666666",
    "ytick.color": "#666666",
    "axes.titleweight": "bold",
})
TEXT = "#191919"
MUTED = "#666666"


def save(fig, name: str):
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    path = FIG_DIR / f"{name}.png"
    fig.savefig(path, dpi=FIG_DPI, bbox_inches="tight", facecolor="white")
    return path


def _match_clock(df: pd.DataFrame, period_ends: dict) -> pd.Series:
    """Devre uzatmaları çakışmasın diye kesintisiz bir 'maç saati' üretir.

    İkinci yarı StatsBomb'da 45. dakikadan başlar; ilk yarının uzatmaları
    45'i geçtiği için çizgi geri gitmesin diye ilk yarının uzatması kadar kaydırılır.
    """
    t = df["minute"] + df["second"] / 60
    offset = {1: 0.0}
    nominal_start = {2: 45, 3: 90, 4: 105}
    for p in (2, 3, 4):
        offset[p] = offset[p - 1] + max(0.0, period_ends.get(p - 1, 0) - nominal_start[p])
    return t + df["period"].map(offset)


def xg_flow(shots: pd.DataFrame, own_goals: pd.DataFrame, period_ends: dict,
            opponent: str, title: str, ax):
    """Tek maç için birikimli xG akış grafiği (adım grafiği), goller işaretli."""
    shots = shots.assign(clock=_match_clock(shots, period_ends))
    og = own_goals.assign(clock=_match_clock(own_goals, period_ends))
    end = _match_clock(pd.DataFrame({"minute": [int(period_ends[max(period_ends)])],
                                     "second": [0], "period": [max(period_ends)]}),
                       period_ends).iloc[0]
    ht = _match_clock(pd.DataFrame({"minute": [45], "second": [0], "period": [2]}),
                      period_ends).iloc[0]

    for team, color in ((TEAM, TEAM_COLOR), (opponent, OPP_COLOR)):
        s = shots[shots["team"] == team]
        x = np.concatenate([[0], s["clock"].to_numpy(), [end]])
        y = np.concatenate([[0], s["xg"].cumsum().to_numpy(), [s["xg"].sum()]])
        ax.step(x, y, where="post", color=color, lw=2)
        g = s[s["is_goal"]]
        ax.scatter(g["clock"], s["xg"].cumsum()[g.index], s=70, color=color,
                   edgecolor="white", linewidth=2, zorder=3)
        ax.text(end + 1, y[-1], f"{TEAM_TR[team]} {y[-1]:.2f}", color=TEXT,
                va="center", fontsize=8)
        # Kendi kalesine gol: şut olmadığından xG eğrisinde artış yok; içi boş işaret
        for _, o in og[og["team"] == team].iterrows():
            yv = s.loc[s["clock"] <= o["clock"], "xg"].sum()
            ax.scatter(o["clock"], yv, s=70, facecolor="white", edgecolor=color,
                       linewidth=2, zorder=3)

    ax.axvline(ht, color="#cccccc", lw=1, ls="--", zorder=0)
    ticks = [0, 15, 30, 45]
    ax.set_xticks([*ticks, ht + 15, ht + 30, ht + 45])
    ax.set_xticklabels([*map(str, ticks), "60", "75", "90"])
    ax.set_xlim(0, end + 1)
    ax.set_title(title, loc="left", fontsize=10, color=TEXT)
    ax.grid(axis="y", color="#eeeeee", lw=0.8)


def xg_flow_grid(matches, shots_by_match, og_by_match, ends_by_match):
    """Beş maçın xG akışını tek figürde, ortak y ekseniyle gösterir."""
    fig, axes = plt.subplots(len(matches), 1, figsize=(8, 2.6 * len(matches)),
                             sharey=True)
    for ax, (_, m) in zip(axes, matches.iterrows()):
        mid = m["match_id"]
        title = (f"{STAGE_TR[m['competition_stage']]} · Türkiye {m['team_score']}–"
                 f"{m['opp_score']} {TEAM_TR[m['opponent']]}")
        xg_flow(shots_by_match[mid], og_by_match[mid], ends_by_match[mid],
                m["opponent"], title, ax)
        ax.set_ylabel("Birikimli xG")
    axes[-1].set_xlabel("Dakika")
    fig.suptitle("Maç maç xG akışı", x=0.02, y=0.995, ha="left", fontsize=14,
                 fontweight="bold", color=TEXT)
    fig.text(0.02, 0.972, "Dolu nokta: şuttan gol · İçi boş nokta: kendi kalesine gol (xG'ye yansımaz)"
             " · Kesikli çizgi: devre arası", fontsize=8, color=MUTED)
    fig.tight_layout(rect=(0, 0, 0.93, 0.965))
    return fig


def xg_vs_goals(summary: pd.DataFrame):
    """Maç başına xG (çubuk) ve şuttan gelen gol (elmas), iki taraf için."""
    labels = [f"{TEAM_TR[o]}\n({STAGE_TR[s]})" for o, s in zip(summary["opponent"], summary["stage"])]
    y = np.arange(len(summary))[::-1]
    h = 0.36
    fig, ax = plt.subplots(figsize=(8, 5))
    for offset, xg_col, g_col, color, name in (
            (h / 2, "xg", "shot_goals", TEAM_COLOR, "Türkiye"),
            (-h / 2, "xga", "shot_goals_against", OPP_COLOR, "Rakip")):
        ax.barh(y + offset, summary[xg_col], height=h - 0.04, color=color,
                label=f"{name} xG")
        ax.scatter(summary[g_col], y + offset, marker="D", s=40, color="white",
                   edgecolor=TEXT, linewidth=1.5, zorder=3, clip_on=False)
        # Değer etiketi çubuğun içinde, sağ uca yaslı; gol işareti o bölgeye
        # düşüyorsa çakışmasın diye çubuğun dışına yazılır.
        for yi, v, g in zip(y + offset, summary[xg_col], summary[g_col]):
            if v - 0.35 <= g <= v:
                ax.text(v + 0.04, yi, f"{v:.2f}", va="center", ha="left",
                        fontsize=8, color=TEXT, fontweight="bold")
            else:
                ax.text(v - 0.04, yi, f"{v:.2f}", va="center", ha="right",
                        fontsize=8, color="white", fontweight="bold")
    ax.scatter([], [], marker="D", s=40, color="white", edgecolor=TEXT,
               linewidth=1.5, label="Şuttan gelen gol")
    ax.set_yticks(y, labels)
    ax.set_xlabel("xG / gol")
    ax.grid(axis="x", color="#eeeeee", lw=0.8)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="lower right", fontsize=8)
    ax.set_title("Üretilen ve izin verilen xG, gerçekleşen gollerle", loc="left",
                 fontsize=13, color=TEXT)
    fig.tight_layout()
    return fig


def shot_map_pair(team_shots: pd.DataFrame, opp_shots: pd.DataFrame):
    """Yan yana iki yarı saha: Türkiye'nin şutları ve rakiplerin Türkiye'ye karşı şutları.

    Nokta alanı xG ile orantılı; koyu kenarlı dolu işaret = gol, saydam = gol olmayan şut.
    """
    from mplsoccer import VerticalPitch

    pitch = VerticalPitch(pitch_type="statsbomb", half=True, line_color="#bbbbbb",
                          linewidth=1, goal_type="box", pad_bottom=2)
    fig, axes = pitch.draw(nrows=1, ncols=2, figsize=(12, 6.4))
    size = lambda xg: 40 + xg * 900

    for ax, s, color, title in (
            (axes[0], team_shots, TEAM_COLOR, "Türkiye'nin şutları"),
            (axes[1], opp_shots, OPP_COLOR, "Rakiplerin Türkiye'ye karşı şutları")):
        miss, goal = s[~s["is_goal"]], s[s["is_goal"]]
        pitch.scatter(miss["x"], miss["y"], s=size(miss["xg"]), ax=ax,
                      color=color, alpha=0.35, edgecolors=color, linewidth=1)
        pitch.scatter(goal["x"], goal["y"], s=size(goal["xg"]), ax=ax,
                      color=color, edgecolors=TEXT, linewidth=1.5, zorder=3)
        ax.set_title(title, fontsize=13, color=TEXT, loc="left", fontweight="bold")
        ax.text(0.0, -0.04, f"{len(s)} şut · {int(s['is_goal'].sum())} gol · "
                f"{s['xg'].sum():.2f} xG · şut başına {s['xg'].mean():.3f} xG",
                transform=ax.transAxes, ha="left", va="top", fontsize=10, color=TEXT)

    handles = [plt.scatter([], [], s=size(v), color="#dddddd", edgecolors="#999999")
               for v in (0.05, 0.2, 0.5)]
    fig.legend(handles, ["0.05", "0.20", "0.50"], title="Nokta alanı = xG",
               loc="lower right", ncol=3, frameon=False, fontsize=8,
               title_fontsize=8, bbox_to_anchor=(0.98, 0.0), labelspacing=1.5,
               borderpad=1)
    fig.text(0.02, 0.02, "Koyu kenarlı dolu nokta: gol · Saydam nokta: gol olmayan şut\n"
             "Kendi kalesine goller şut olmadığından haritada yok · Veri: StatsBomb Open Data",
             fontsize=8, color=MUTED, va="bottom")
    return fig
