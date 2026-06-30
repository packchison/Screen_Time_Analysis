import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import rcParams

# ======================================
# Font
# ======================================

rcParams["font.family"] = "Yu Gothic"
rcParams["axes.unicode_minus"] = False

# ======================================
# Read CSV
# ======================================

may = pd.read_csv("ScreenAnalyze5.csv")
jun = pd.read_csv("ScreenAnalyze6.csv")

for df in (may, jun):
    df.replace(r"\(.*?\)", "", regex=True, inplace=True)

    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# ======================================
# Apps
# ======================================

apps = [
    "YouTube",
    "LINE",
    "X",
    "Instagram",
    "Tiktok",
]

may_mean = may[apps].mean()
jun_mean = jun[apps].mean()

# ======================================
# Colors
# ======================================

may_color = "#4E79A7"
jun_color = "#E15759"

# ======================================
# Figure
# ======================================

fig, ax = plt.subplots(figsize=(12,6))

fig.patch.set_facecolor("#FAFAF8")
ax.set_facecolor("#F5F5F2")

x = np.arange(len(apps))
width = 0.36

bars1 = ax.bar(
    x-width/2,
    may_mean,
    width,
    color=may_color,
    label="May"
)

bars2 = ax.bar(
    x+width/2,
    jun_mean,
    width,
    color=jun_color,
    label="June"
)

# ======================================
# Value Labels
# ======================================

for bars in (bars1, bars2):

    for bar in bars:

        h = bar.get_height()

        ax.text(
            bar.get_x()+bar.get_width()/2,
            h+0.04,
            f"{h:.2f}",
            ha="center",
            fontsize=9
        )

# ======================================
# Difference Annotation
# ======================================

for i in range(len(apps)):

    diff = jun_mean.iloc[i] - may_mean.iloc[i]

    ax.text(
        x[i],
        max(may_mean.iloc[i], jun_mean.iloc[i]) + 0.22,
        f"{diff:+.2f}",
        ha="center",
        fontsize=10,
        color=(
            "#2E7D32" if diff > 0
            else "#C62828"
        ),
        fontweight="bold"
    )

# ======================================
# Grid
# ======================================

ax.grid(
    axis="y",
    linestyle="--",
    alpha=.35
)

ax.set_axisbelow(True)

# ======================================
# Axis
# ======================================

ax.set_xticks(x)
ax.set_xticklabels(
    apps,
    fontsize=11,
    rotation=20
)

ax.set_ylabel(
    "Average Hours / Day",
    fontsize=12
)

ax.tick_params(axis="y",labelsize=11)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ======================================
# Legend
# ======================================

ax.legend(
    frameon=False,
    fontsize=11
)

# ======================================
# Title
# ======================================

fig.text(
    .12,
    .965,
    "Average Daily Usage by Application",
    fontsize=18,
    weight="bold"
)

fig.text(
    .12,
    .925,
    "Comparison between May and June 2025",
    fontsize=10,
    color="gray"
)

plt.tight_layout(rect=[0,0,1,.91])

plt.savefig(
    "month_compare_apps.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

plt.show()