import pandas as pd
import matplotlib.pyplot as plt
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

    df.replace(r"\(.*?\)", "", regex=True, inplace=True)

    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

df = pd.concat([may, jun], ignore_index=True)

# ==========================================
# Columns
# ==========================================

cols = [
    "X",
    "YouTube",
    "LINE",
    "Instagram",
    "Tiktok",
    "BeReal",
    "Game",
    "SNS",
    "Sum"
]

corr = df[cols].corr()

# ==========================================
# Figure
# ==========================================

fig, ax = plt.subplots(figsize=(9,8))

fig.patch.set_facecolor("#FAFAF8")
ax.set_facecolor("#F5F5F2")

im = ax.imshow(
    corr,
    cmap="RdBu_r",
    vmin=-1,
    vmax=1
)

# ==========================================
# Tick
# ==========================================

ax.set_xticks(np.arange(len(cols)))
ax.set_yticks(np.arange(len(cols)))

ax.set_xticklabels(
    cols,
    rotation=45,
    ha="right",
    fontsize=11
)

ax.set_yticklabels(
    cols,
    fontsize=11
)

# ==========================================
# Values
# ==========================================

for i in range(len(cols)):
    for j in range(len(cols)):

        value = corr.iloc[i, j]

        ax.text(
            j,
            i,
            f"{value:.2f}",
            ha="center",
            va="center",
            fontsize=9,
            color="white" if abs(value) > 0.5 else "black",
            weight="bold"
        )

# ==========================================
# Colorbar
# ==========================================

cbar = fig.colorbar(
    im,
    ax=ax,
    shrink=.85
)

cbar.set_label(
    "Pearson correlation",
    fontsize=11
)

# ==========================================
# Grid
# ==========================================

ax.set_xticks(np.arange(-.5,len(cols),1),minor=True)
ax.set_yticks(np.arange(-.5,len(cols),1),minor=True)

ax.grid(
    which="minor",
    color="white",
    linewidth=2
)

ax.tick_params(which="minor",bottom=False,left=False)

# ==========================================
# Title
# ==========================================

fig.text(
    .11,
    .965,
    "Correlation Matrix of Screen Time Variables",
    fontsize=18,
    weight="bold"
)

fig.text(
    .11,
    .925,
    "May–June 2025 (Pearson Correlation)",
    fontsize=10,
    color="gray"
)

plt.tight_layout(rect=[0,0,1,.91])

plt.savefig(
    "correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

plt.show()