"""Makes the charts for the slides and saves them to slides/images/.

The numbers are copied by hand from the notebook outputs
(baseline.ipynb, credit_history_features.ipynb, final_model.ipynb).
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


# ---- numbers from final_model.ipynb (validation set) -------------------------
FINAL_CAUGHT = {"5%": 22, "10%": 35, "20%": 54, "30%": 67}   # riskiest X% -> share of defaulters
BASELINE_CAUGHT = dict(zip(SHARES, CAUGHT["Logistic regression"]))

DRIVERS = [                  # (plain name, mean |SHAP|, "safer"/"riskier")
    ("external credit score 2", 0.312, "safer"),
    ("external credit score 3", 0.300, "safer"),
    ("external credit score 1", 0.163, "safer"),
    ("price of the goods", 0.141, "safer"),
    ("got less than asked before", 0.105, "riskier"),
    ("loan amount", 0.098, "riskier"),
    ("years in current job", 0.097, "safer"),
    ("unpaid share of other loans", 0.096, "riskier"),
]

EXT_SCORE = {                # average external credit score
    "Good clients": 0.52,
    "Missed defaulters": 0.48,
    "Caught defaulters": 0.275,
}

PER_100 = {                  # at the cut-off (review riskiest 12%), per 100 applicants
    "caught": 3,             # defaulters sent to review
    "missed": 5,             # defaulters not reviewed
    "reviewed_good": 9,      # good clients sent to review
}
# -----------------------------------------------------------------------------


def capture_final():
    series = {"Random choice": [int(s[:-1]) for s in SHARES],
              "Baseline (logistic regression)": [BASELINE_CAUGHT[s] for s in SHARES],
              "Final model": [FINAL_CAUGHT[s] for s in SHARES]}
    colors = [GRAY, ORANGE, BLUE]
    width = 0.26
    fig, ax = plt.subplots(figsize=(8, 5))
    for k, ((name, vals), color) in enumerate(zip(series.items(), colors)):
        pos = [i + (k - 1) * width for i in range(len(SHARES))]
        bars = ax.bar(pos, vals, width=width - 0.03, color=color, label=name)
        for bar, v in zip(bars, vals):
            ax.text(bar.get_x() + bar.get_width() / 2, v + 1, f"{v}%", ha="center", color=INK, fontsize=13)
    ax.set_xticks(range(len(SHARES)), [f"riskiest {s}" for s in SHARES])
    ax.set_ylabel("share of all defaulters caught")
    ax.set_ylim(0, 80)
    ax.yaxis.grid(True, color=LIGHT)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0, labelcolor=INK)
    ax.legend(frameon=False, loc="upper left")
    fig.savefig(OUT / "capture_final.png")
    plt.close(fig)


def drivers_chart():
    d = DRIVERS[::-1]
    color_of = {"riskier": ORANGE, "safer": BLUE}
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.barh([x[0] for x in d], [x[1] for x in d], color=[color_of[x[2]] for x in d], height=0.6)
    ax.set_xlabel("average impact on the risk score")
    ax.tick_params(axis="y", length=0, labelcolor=INK, labelsize=15)
    ax.spines["left"].set_visible(False)
    ax.set_xticks([])
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (BLUE, ORANGE)]
    ax.legend(handles, ["higher → safer", "higher → riskier"], frameon=False, loc="lower right", fontsize=14)
    fig.savefig(OUT / "drivers.png")
    plt.close(fig)


def missed_look_good():
    names = list(EXT_SCORE)
    vals = list(EXT_SCORE.values())
    colors = [GRAY, ORANGE, BLUE]
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    bars = ax.barh(names, vals, color=colors, height=0.6)
    ax.invert_yaxis()
    for bar, v in zip(bars, vals):
        ax.text(v + 0.01, bar.get_y() + bar.get_height() / 2, f"{v:.2f}", va="center", color=INK, fontsize=15)
    ax.set_xlim(0, 0.62)
    ax.set_xticks([])
    ax.set_xlabel("average external credit score (higher = safer)")
    ax.tick_params(axis="y", length=0, labelcolor=INK, labelsize=15)
    ax.spines["left"].set_visible(False)
    fig.savefig(OUT / "missed_look_good.png")
    plt.close(fig)


def decision_waffle():
    """100 applicants at the chosen cut-off."""
    order = ([ORANGE] * PER_100["caught"] + [BLUE] * PER_100["missed"]
             + ["#9cc3ef"] * PER_100["reviewed_good"])
    order += [LIGHT] * (100 - len(order))
    fig, ax = plt.subplots(figsize=(5, 5))
    for i, color in enumerate(order):
        row, col = divmod(i, 10)
        ax.add_patch(FancyBboxPatch((col + 0.1, 9 - row + 0.1), 0.8, 0.8,
                                    boxstyle="round,pad=0,rounding_size=0.15", color=color, lw=0))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(OUT / "decision_waffle.png")
    plt.close(fig)


if __name__ == "__main__":
    waffle()
    auc_bars()
    capture_bars()
    refusal_bars()
    capture_final()
    drivers_chart()
    missed_look_good()
    decision_waffle()
    print("saved to", OUT)
