"""Build the charts in media/charts/ from the CSVs in data/.

Usage: python tools/make_charts.py
Needs matplotlib. Deterministic: same CSVs, same PNGs (no timestamps in metadata).
"""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "media" / "charts"

BG = "#10161a"
FG = "#e6ecef"
MUTED = "#7d8b93"
GRID = "#24303a"
ECHO = "#3fe0d0"     # the echo's turquoise
WARM = "#e0a458"     # second series

plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "axes.edgecolor": GRID, "axes.labelcolor": FG, "text.color": FG,
    "xtick.color": MUTED, "ytick.color": MUTED, "grid.color": GRID,
    "font.size": 13, "axes.titlesize": 17, "axes.titleweight": "bold",
    "axes.spines.top": False, "axes.axisbelow": True, "axes.spines.right": False,
    "svg.hashsalt": "echo", "font.family": "DejaVu Sans",
})


def rows(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def save(fig, name, note):
    fig.text(0.01, 0.015, note, color=MUTED, fontsize=10, ha="left")
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / name, dpi=100, metadata={"Software": None})
    plt.close(fig)


def c1():
    r = rows("c1-power-drift.csv")
    t = [int(x["seconds"]) for x in r]
    dps = [float(x["player_dps"]) for x in r]
    hp = [float(x["enemy_hp"]) for x in r]
    fig, ax = plt.subplots(figsize=(16, 7.5))
    fig.subplots_adjust(left=0.08, right=0.97, top=0.86, bottom=0.14)
    ax.plot(t, dps, color=ECHO, lw=3, marker="o", ms=9, label="Player DPS")
    ax.plot(t, hp, color=WARM, lw=3, marker="o", ms=9, label="Regular enemy health")
    ax.set_yscale("log")
    ax.set_xticks(t)
    ax.set_xlabel("Run time (s)")
    ax.set_ylabel("DPS and enemy health (log scale)")
    ax.grid(True, axis="y", alpha=0.6)
    for x, d, h, k in zip(t, dps, hp, r):
        ax.annotate(f"{k['ratio']}x", (x, d), textcoords="offset points", xytext=(0, 12),
                    ha="center", color=ECHO, fontsize=12)
    ax.annotate("Antaeus died in 1.2 s at 90 s\n(target: 30-40 s)", (90, 1265), xytext=(130, 40),
                color=FG, fontsize=12, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.legend(frameon=False, loc="upper left")
    ax.set_title("Before the time gate, the DPS-to-health ratio grew from 2.2 to 612 in 300 s (278x)", loc="left")
    save(fig, "c1-power-drift.png",
         "Simulation of the real upgrade pool, 6 Sep 2026, before version 1.1. Labels: DPS / enemy health.")


def c2():
    r = rows("c2-weapon-passes.csv")
    last = lambda x: float(x["pass4_s"] or x["pass3_s"])
    r.sort(key=last)
    names = [x["weapon"] for x in r]
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(16, 7.5), gridspec_kw={"width_ratios": [3, 1.3]})
    fig.subplots_adjust(left=0.08, right=0.97, top=0.84, bottom=0.14, wspace=0.25)
    for i, x in enumerate(r):
        p1, p3 = float(x["pass1_s"]), float(x["pass3_s"])
        ax.plot([p1, last(x)], [i, i], color=GRID, lw=6, solid_capstyle="round", zorder=1)
        ax.scatter([p1], [i], color=MUTED, s=110, zorder=2)
        if x["pass4_s"]:
            ax.scatter([p3], [i], color=WARM, s=70, zorder=2)
        ax.scatter([last(x)], [i], color=ECHO, s=130, zorder=3)
    ax.set_yticks(range(len(names)), names)
    ax.invert_yaxis()
    ax.set_xlabel("Seconds to kill all six bosses (lower is stronger)")
    ax.grid(True, axis="x", alpha=0.6)
    ax.scatter([], [], color=MUTED, s=110, label="Pass 1")
    ax.scatter([], [], color=WARM, s=70, label="Pass 3 (where a pass 4 followed)")
    ax.scatter([], [], color=ECHO, s=130, label="Latest pass")
    ax.legend(frameon=False, loc="upper right", fontsize=11)
    w1 = [int(x["pass1_won"]) for x in r]
    wl = [int(x["pass4_won"] or x["pass3_won"]) for x in r]
    y = range(len(names))
    bx.barh([i - 0.2 for i in y], w1, height=0.38, color=MUTED, label="Pass 1")
    bx.barh([i + 0.2 for i in y], wl, height=0.38, color=ECHO, label="Latest")
    bx.set_yticks(list(y), [""] * len(names))
    bx.legend(frameon=False, loc="lower right", fontsize=11)
    bx.invert_yaxis()
    bx.set_xlim(0, 5)
    bx.set_xticks(range(6))
    bx.set_xlabel("Normal runs won (of 5)")
    for i in y:
        if w1[i] == 0:
            bx.text(0.08, i - 0.2, "0", va="center", color=MUTED, fontsize=10)
    bx.grid(True, axis="x", alpha=0.6)
    fig.suptitle("Tuning passes narrowed the gap between eight weapons from 87-423 s to 81-200 s", x=0.08, ha="left",
                 fontsize=17, fontweight="bold", y=0.95)
    save(fig, "c2-weapon-passes.png",
         "Test bot, medium skill, seeds 1-5, 12-13 Oct 2026, before version 1.1. Assault Rifle's sum moves 143-163 between runs.")


def c3():
    r = rows("c3-boss-playbook.csv")
    names = [x["boss"] for x in r]
    a = [float(x["damage_a"]) for x in r]
    b = [float(x["damage_b"]) for x in r]
    fig, ax = plt.subplots(figsize=(16, 7.5))
    fig.subplots_adjust(left=0.08, right=0.97, top=0.86, bottom=0.14)
    x = range(len(names))
    ax.bar([i - 0.2 for i in x], a, width=0.38, color=ECHO, label="Plays the weak point")
    ax.bar([i + 0.2 for i in x], b, width=0.38, color=MUTED, label="Ignores it")
    for i in x:
        ax.text(i - 0.2, a[i] + 1.5, f"{a[i]:.0f}", ha="center", color=FG, fontsize=12)
        ax.text(i + 0.2, b[i] + 1.5, f"{b[i]:.0f}", ha="center", color=FG, fontsize=12)
    ax.set_xticks(list(x), names)
    ax.set_ylabel("Average damage taken in the fight")
    ax.grid(True, axis="y", alpha=0.6)
    ax.legend(frameon=False, loc="upper left")
    ax.set_title("The weak point pays on three of five bosses", loc="left")
    save(fig, "c3-boss-playbook.png",
         "Test bot, medium skill, seeds 1-6, 12 Oct 2026. Lion and Typhon: the extra damage comes from one seed each.")


def c4():
    r = rows("c4-echo-aim.csv")
    names = [x["rule"] for x in r]
    fig, ax = plt.subplots(figsize=(16, 6))
    fig.subplots_adjust(left=0.2, right=0.97, top=0.84, bottom=0.17)
    for i, x in enumerate(r):
        lo, hi = float(x["share_min_pct"]), float(x["share_max_pct"])
        col = ECHO if "chosen" in x["rule"] else MUTED
        ax.barh(i, hi - lo, left=lo, height=0.45, color=col)
        ax.text(hi + 0.6, i, f"{lo:.0f}-{hi:.0f}%", va="center", color=FG, fontsize=13)
    ax.set_yticks(range(len(names)), names)
    ax.invert_yaxis()
    ax.set_xlim(0, 40)
    ax.set_xlabel("Echo's share of total damage (range across four play styles)")
    ax.grid(True, axis="x", alpha=0.6)
    ax.set_title("The echo kept its recorded direction and gained a 50-degree cone", loc="left")
    save(fig, "c4-echo-aim.png",
         "Simulation, 180 s runs, 4 play styles, Sep 2026. Full re-aim reached a 69-84% hit rate and was rejected: it turns the echo into a turret.")


if __name__ == "__main__":
    for f in (c1, c2, c3, c4):
        f()
    print("charts written to", OUT)
