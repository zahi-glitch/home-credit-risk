"""Makes the charts for the slides and saves them to slides/images/.

The numbers are copied by hand from the notebook outputs
(baseline.ipynb, credit_history_features.ipynb).
If the results change, update them here and run again:

    uv run python slides/make_images.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).parent / "images"
OUT.mkdir(exist_ok=True)

# ---- numbers from baseline.ipynb (validation set, 61,503 clients) ----------
DEFAULT_RATE = 0.081

AUC = {                      # model -> ROC-AUC
    "Dummy (nobody defaults)": 0.500,
    "Loan-to-income ratio": 0.498,
    "Average of external scores": 0.716,
    "Logistic regression": 0.741,
}

SHARES = ["5%", "10%", "20%", "30%"]     # riskiest share of applicants checked
CAUGHT = {                               # share of all defaulters caught
    "Random choice": [5, 10, 20, 30],
    "Simple rule (external scores)": [17, 28, 47, 60],
    "Logistic regression": [19, 32, 49, 62],
}
# ---- numbers from credit_history_features.ipynb ------------------------------
# default rate by share of past Home Credit applications that were refused
REFUSAL = {                  # group -> (default rate in %, number of applicants)
    "never refused": (7.1, 190763),
    "up to 25%": (8.1, 47397),
    "25-50%": (11.3, 41739),
    "over 50%": (15.9, 11158),
}
# -----------------------------------------------------------------------------

BLUE, ORANGE, GRAY, LIGHT = "#257de0", "#f47230", "#a6a6a6", "#e7e7e7"
INK, INK2, AXIS = "#191919", "#666666", "#c2c2c2"

plt.rcParams.update({
    "font.size": 14,
    "axes.edgecolor": AXIS,
    "axes.labelcolor": INK2,
    "xtick.color": INK2,
    "ytick.color": INK2,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.transparent": True,   # charts blend into the slide background
})


def waffle():
    """10 x 10 grid: how many out of 100 clients defaulted."""
    n_default = round(DEFAULT_RATE * 100)
    fig, ax = plt.subplots(figsize=(5, 5))
    for i in range(100):
        row, col = divmod(i, 10)
        color = BLUE if i < n_default else LIGHT
        ax.add_patch(FancyBboxPatch((col + 0.1, 9 - row + 0.1), 0.8, 0.8,
                                    boxstyle="round,pad=0,rounding_size=0.15",
                                    color=color, lw=0))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(OUT / "defaults_waffle.png", transparent=True)
    plt.close(fig)


def auc_bars():
    names = list(AUC)
    values = list(AUC.values())
    colors = [BLUE if n == "Logistic regression" else GRAY for n in names]

    fig, ax = plt.subplots(figsize=(10, 4.2))
    bars = ax.barh(names, values, color=colors, height=0.6)
    ax.invert_yaxis()
    ax.axvline(0.5, color=INK2, lw=1, ls="--")
    ax.text(0.5, -0.65, "coin flip", color=INK2, ha="center", fontsize=12)
    for bar, v in zip(bars, values):
        ax.text(v + 0.012, bar.get_y() + bar.get_height() / 2, f"{v:.3f}",
                va="center", color=INK, fontsize=14)
    ax.set_xlim(0, 1)
    ax.set_xlabel("ROC-AUC on the validation set")
    ax.tick_params(axis="y", length=0, labelcolor=INK)
    ax.spines["left"].set_visible(False)
    fig.savefig(OUT / "auc_comparison.png")
    plt.close(fig)


def capture_bars():
    colors = {"Random choice": GRAY,
              "Simple rule (external scores)": ORANGE,
              "Logistic regression": BLUE}
    width = 0.26
    x = range(len(SHARES))

    fig, ax = plt.subplots(figsize=(10, 5))
    for k, (name, vals) in enumerate(CAUGHT.items()):
        pos = [i + (k - 1) * width for i in x]
        bars = ax.bar(pos, vals, width=width - 0.03, color=colors[name], label=name)
        for bar, v in zip(bars, vals):
            ax.text(bar.get_x() + bar.get_width() / 2, v + 1, f"{v}%",
                    ha="center", color=INK, fontsize=12)
    ax.set_xticks(list(x), [f"riskiest {s}" for s in SHARES])
    ax.set_ylabel("share of all defaulters caught")
    ax.set_ylim(0, 75)
    ax.yaxis.grid(True, color=LIGHT)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0, labelcolor=INK)
    ax.legend(frameon=False, loc="upper left")
    fig.savefig(OUT / "capture.png")
    plt.close(fig)


def refusal_bars():
    """Default rate by how often the applicant was refused before."""
    names = list(REFUSAL)
    rates = [v[0] for v in REFUSAL.values()]
    colors = [GRAY, GRAY, BLUE, BLUE]

    fig, ax = plt.subplots(figsize=(7, 5))
    bars = ax.bar(names, rates, color=colors, width=0.6)
    for bar, v in zip(bars, rates):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 0.3, f"{v}%",
                ha="center", color=INK, fontsize=14)
    ax.set_ylabel("default rate")
    ax.set_xlabel("share of past applications refused")
    ax.set_ylim(0, 18)
    ax.yaxis.grid(True, color=LIGHT)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0, labelcolor=INK)
    fig.savefig(OUT / "refusal_default_rate.png")
    plt.close(fig)


if __name__ == "__main__":
    waffle()
    auc_bars()
    capture_bars()
    refusal_bars()
    print("saved to", OUT)
