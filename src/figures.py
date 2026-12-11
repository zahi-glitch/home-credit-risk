"""Charts saved to figures/ by the pipeline (the slide charts are made by slides/make_images.py)."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

BLUE, ORANGE, GRAY, LIGHT, INK = "#257de0", "#f47230", "#a6a6a6", "#e7e7e7", "#191919"
plt.rcParams.update({"font.size": 12, "axes.spines.top": False, "axes.spines.right": False,
                     "savefig.dpi": 150, "savefig.bbox": "tight"})


def auc_comparison(results, path):
    names = list(results)
    vals = [results[n]["roc_auc"] for n in names]
    fig, ax = plt.subplots(figsize=(9, 0.6 * len(names) + 1))
    bars = ax.barh(names, vals, color=[BLUE if n == names[-1] else GRAY for n in names])
    ax.invert_yaxis()
    ax.axvline(0.5, color=INK, lw=1, ls="--")
    for b, v in zip(bars, vals):
        ax.text(v + 0.01, b.get_y() + b.get_height() / 2, f"{v:.3f}", va="center")
    ax.set_xlim(0, 1)
    ax.set_xlabel("ROC-AUC on the validation set")
    fig.savefig(path)
    plt.close(fig)


def capture(curves: dict, path):
    """curves: {model name: {"5%": x, "10%": y, ...}}"""
    shares = list(next(iter(curves.values())))
    width = 0.8 / (len(curves) + 1)
    fig, ax = plt.subplots(figsize=(9, 5))
    all_curves = {"random": {s: float(s[:-1]) for s in shares}, **curves}
    colors = [GRAY, ORANGE, BLUE, "#9cc3ef", INK]
    for k, (name, c) in enumerate(all_curves.items()):
        pos = [i + (k - len(all_curves) / 2 + 0.5) * width for i in range(len(shares))]
        ax.bar(pos, [c[s] for s in shares], width=width * 0.9, label=name, color=colors[k % len(colors)])
    ax.set_xticks(range(len(shares)), [f"riskiest {s}" for s in shares])
    ax.set_ylabel("share of all defaulters caught (%)")
    ax.legend(frameon=False)
    fig.savefig(path)
    plt.close(fig)


def cost_curve(cut: dict, path):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(cut["curve_share_%"], cut["curve_saving_%"], color=BLUE)
    ax.axvline(cut["share_checked_%"], color=INK, ls="--", lw=1)
    ax.set_xlim(0, 60)
    ax.set_ylim(0, max(10, cut["cost_saving_%"] * 1.3))
    ax.set_xlabel("share of applications checked by hand (%)")
    ax.set_ylabel("cost saved vs. checking nobody (%)")
    ax.set_title(f"missed defaulter = {cut['ratio']}× a manual check")
    fig.savefig(path)
    plt.close(fig)


def drivers(drv, path):
    d = drv.iloc[::-1]
    colors = [ORANGE if x == "higher → riskier" else BLUE if x == "higher → safer" else GRAY for x in d["direction"]]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.barh(d["plain"], d["mean_abs_shap"], color=colors)
    ax.set_xlabel("average impact on the risk score (mean |SHAP|)")
    ax.set_title("blue: higher → safer · orange: higher → riskier · grey: category")
    fig.savefig(path)
    plt.close(fig)


def caught_by_group(report, title, path):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.bar([str(i) for i in report.index], report["caught_%"], color=BLUE)
    ax.set_ylabel("share of defaulters caught (%)")
    ax.set_title(title)
    fig.savefig(path)
    plt.close(fig)


def calibration(cal, path):
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.plot(cal["predicted_pct"], cal["actual_pct"], "o-", color=BLUE)
    lim = max(cal.max()) * 1.05
    ax.plot([0, lim], [0, lim], "--", color=GRAY)
    ax.set_xlabel("predicted default rate (%)")
    ax.set_ylabel("actual default rate (%)")
    fig.savefig(path)
    plt.close(fig)
