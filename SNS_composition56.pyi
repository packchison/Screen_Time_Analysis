import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import rcParams
import numpy as np

# =====================================
# Font
# =====================================

rcParams["font.family"] = "Yu Gothic"
rcParams["axes.unicode_minus"] = False

# =====================================
# Read CSV
# =====================================

may = pd.read_csv("ScreenAnalyze5.csv")
jun = pd.read_csv("ScreenAnalyze6.csv")

for df in [may, jun]:

    df.replace(r"\(.*?\)", "", regex=True, inplace=True)

    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# =====================================
# Apps
# =====================================

apps = [
    "YouTube",
    "LINE",
    "X",
    "Instagram",
    "Tiktok",
]

# =====================================
# Mean
# =====================================

may_mean = may[apps].mean()
jun_mean = jun[apps].mean()

# 構成比(%)

may_ratio = may_mean / may_mean.sum() * 100
jun_ratio = jun_mean / jun_mean.sum() * 100

# =====================================
# Colors
# =====================================

colors = {
    "YouTube":"#E8453C",
    "LINE":"#06C755",
    "X":"#1A1A2E",
    "Instagram":"#C13584",
    "Tiktok":"#111111",
    "BeReal":"#FFD400"
}

# =====================================
# Figure
# =====================================

fig, ax = plt.subplots(figsize=(8,7))

fig.patch.set_facecolor("#FAFAF8")
ax.set_facecolor("#F5F5F2")

months = ["May","June"]

bottom = np.zeros(2)

# =====================================
# Plot
# =====================================

for app in apps:

    values = [
        may_ratio[app],
        jun_ratio[app]
    ]

    ax.bar(
        months,
        values,
        bottom=bottom,
        color=colors[app],
        edgecolor="white",
        linewidth=1,
        width=.6,
        label=app
    )

    # ラベル

    for i, v in enumerate(values):

        if v > 4:

            ax.text(
                i,
                bottom[i]+v/2,
                f"{v:.1f}%",
                ha="center",
                va="center",
                fontsize=10,
                color="white",
                weight="bold"
            )

    bottom += values

# =====================================
# Axis
# =====================================

ax.set_ylim(0,100)

ax.set_ylabel(
    "Composition (%)",
    fontsize=12
)

ax.set_yticks(np.arange(0,101,10))

ax.grid(
    axis="y",
    linestyle="--",
    alpha=.3
)

ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# =====================================
# Legend
# =====================================

ax.legend(
    bbox_to_anchor=(1.02,1),
    loc="upper left",
    frameon=False
)

# =====================================
# Title
# =====================================

fig.text(
    .12,
    .965,
    "Composition of SNS Usage",
    fontsize=18,
    weight="bold"
)

fig.text(
    .12,
    .925,
    "Percentage of average SNS usage by application",
    fontsize=10,
    color="gray"
)

plt.tight_layout(rect=[0,0,0.88,.91])

plt.savefig(
    "sns_composition.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

plt.show()