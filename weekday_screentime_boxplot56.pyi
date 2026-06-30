import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
from matplotlib import rcParams

# ============================================
# Font
# ============================================

rcParams["font.family"] = "Yu Gothic"
rcParams["axes.unicode_minus"] = False

# ============================================
# Read CSV
# ============================================

may = pd.read_csv("ScreenAnalyze5.csv")
jun = pd.read_csv("ScreenAnalyze6.csv")

for df in [may, jun]:

    df.replace(r"\(.*?\)", "", regex=True, inplace=True)

    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="ignore")

df = pd.concat([may, jun], ignore_index=True)

# ============================================
# Weekday Order
# ============================================

order = [
    "Mon",
    "Tue",
    "Wed",
    "Thu",
    "Fri",
    "Sat",
    "Sun"
]

data = [
    df[df["Day"] == d]["Sum"].dropna()
    for d in order
]

means = [d.mean() for d in data]
medians = [d.median() for d in data]
maximums = [d.max() for d in data]

# ============================================
# Figure
# ============================================

fig, ax = plt.subplots(figsize=(12,7))

fig.patch.set_facecolor("#FAFAF8")
ax.set_facecolor("#F5F5F2")

colors = [
    "#4E79A7",
    "#59A14F",
    "#F28E2B",
    "#E15759",
    "#B07AA1",
    "#EDC948",
    "#76B7B2"
]

positions = np.arange(1,8)

# ============================================
# Scatter
# ============================================

rng = np.random.default_rng(42)

for i, values in enumerate(data):

    jitter = rng.uniform(-0.18,0.18,len(values))

    ax.scatter(
        values,
        positions[i]+jitter,
        s=30,
        alpha=.35,
        color=colors[i],
        zorder=2
    )

# ============================================
# Boxplot
# ============================================

bp = ax.boxplot(
    data,
    positions=positions,
    vert=False,
    widths=.45,
    patch_artist=True,
    showfliers=False,
    medianprops=dict(
        color="white",
        linewidth=2
    ),
    whiskerprops=dict(
        linewidth=1.3,
        color="#555555"
    ),
    capprops=dict(
        linewidth=1.3,
        color="#555555"
    )
)

for patch, c in zip(bp["boxes"], colors):

    patch.set_facecolor(c)
    patch.set_alpha(.55)

# ============================================
# Mean
# ============================================

for i, mean in enumerate(means):

    ax.scatter(
        mean,
        positions[i],
        marker="D",
        s=65,
        color="white",
        edgecolors=colors[i],
        linewidth=2,
        zorder=5
    )

# ============================================
# Max Annotation
# ============================================

for i, maximum in enumerate(maximums):

    ax.annotate(
        f"Max {maximum:.1f}h",
        xy=(maximum, positions[i]),
        xytext=(maximum+.2, positions[i]),
        fontsize=9,
        color="#666666",
        va="center",
        arrowprops=dict(
            arrowstyle="-",
            lw=.8,
            color="#BBBBBB"
        )
    )

# ============================================
# Axis
# ============================================

ax.set_xlim(left=0)

ax.set_yticks(positions)
ax.set_yticklabels(
    order,
    fontsize=12,
    fontweight="bold"
)

ax.set_xlabel(
    "Screen Time (hours/day)",
    fontsize=12
)

ax.tick_params(axis="x",labelsize=11)

ax.xaxis.set_major_locator(
    ticker.MultipleLocator(2)
)

ax.xaxis.set_minor_locator(
    ticker.MultipleLocator(1)
)

ax.grid(
    which="major",
    axis="x",
    linestyle="--",
    alpha=.45
)

ax.grid(
    which="minor",
    axis="x",
    linestyle=":",
    alpha=.25
)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.invert_yaxis()
# ============================================
# Title
# ============================================

fig.text(
    .12,
    .965,
    "Distribution of Daily Screen Time by Weekday",
    fontsize=18,
    weight="bold"
)

fig.text(
    .12,
    .925,
    "May–June 2025 (n=57)",
    fontsize=10,
    color="gray"
)

plt.tight_layout(rect=[0,0,1,.91])

plt.savefig(
    "weekday_sum_boxplot.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

plt.show()