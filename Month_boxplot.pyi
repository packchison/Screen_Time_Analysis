import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
from matplotlib import rcParams

# ==========================================
# Font
# ==========================================

rcParams["font.family"] = "Yu Gothic"
rcParams["axes.unicode_minus"] = False

# ==========================================
# Read CSV
# ==========================================

may = pd.read_csv("ScreenAnalyze5.csv")
jun = pd.read_csv("ScreenAnalyze6.csv")

for df in (may, jun):

    # ()内を削除
    df.replace(r"\(.*?\)", "", regex=True, inplace=True)

    # 数値化
    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# ==========================================
# Data
# ==========================================

data = [
    may["Sum"].dropna(),
    jun["Sum"].dropna()
]

labels = [
    "May",
    "June"
]

means = [
    d.mean() for d in data
]

maximums = [
    d.max() for d in data
]

colors = [
    "#4E79A7",
    "#E15759"
]

# ==========================================
# Figure
# ==========================================

fig, ax = plt.subplots(figsize=(8,6))

fig.patch.set_facecolor("#FAFAF8")
ax.set_facecolor("#F5F5F2")

positions = np.arange(1,3)

# ==========================================
# Scatter
# ==========================================

rng = np.random.default_rng(42)

for i, values in enumerate(data):

    jitter = rng.uniform(-0.12,0.12,len(values))

    ax.scatter(
        positions[i]+jitter,
        values,
        s=30,
        alpha=.35,
        color=colors[i],
        zorder=2
    )

# ==========================================
# Boxplot
# ==========================================

bp = ax.boxplot(
    data,
    positions=positions,
    widths=.45,
    patch_artist=True,
    showfliers=False,
    medianprops=dict(
        color="white",
        linewidth=2
    ),
    whiskerprops=dict(
        color="#555555",
        linewidth=1.3
    ),
    capprops=dict(
        color="#555555",
        linewidth=1.3
    )
)

for patch, c in zip(bp["boxes"], colors):

    patch.set_facecolor(c)
    patch.set_alpha(.55)

# ==========================================
# Mean
# ==========================================

for i, mean in enumerate(means):

    ax.scatter(
        positions[i],
        mean,
        marker="D",
        s=70,
        color="white",
        edgecolors=colors[i],
        linewidth=2,
        zorder=5
    )

# ==========================================
# Maximum
# ==========================================

for i, maximum in enumerate(maximums):

    ax.annotate(
        f"Max {maximum:.1f}h",
        xy=(positions[i], maximum),
        xytext=(positions[i]+0.12, maximum+0.3),
        fontsize=9,
        color="#666666",
        arrowprops=dict(
            arrowstyle="-",
            color="#BBBBBB"
        )
    )

# ==========================================
# Grid
# ==========================================

ax.yaxis.set_major_locator(
    ticker.MultipleLocator(2)
)

ax.yaxis.set_minor_locator(
    ticker.MultipleLocator(1)
)

ax.grid(
    which="major",
    axis="y",
    linestyle="--",
    alpha=.4
)

ax.grid(
    which="minor",
    axis="y",
    linestyle=":",
    alpha=.25
)

# ==========================================
# Axis
# ==========================================

ax.set_xticks(positions)

ax.set_xticklabels(
    labels,
    fontsize=12,
    fontweight="bold"
)

ax.set_ylabel(
    "Daily Screen Time (hours)",
    fontsize=12
)

ax.tick_params(axis="y",labelsize=11)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ==========================================
# Title
# ==========================================

fig.text(
    .12,
    .965,
    "Distribution of Daily Screen Time by Month",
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
    "month_boxplot.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

plt.show()