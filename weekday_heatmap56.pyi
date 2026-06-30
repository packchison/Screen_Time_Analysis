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
        df[col] = pd.to_numeric(df[col], errors="ignore")

df = pd.concat([may, jun], ignore_index=True)

# ==========================================
# Order
# ==========================================

days = [
    "Mon",
    "Tue",
    "Wed",
    "Thu",
    "Fri",
    "Sat",
    "Sun"
]

apps = [
    "YouTube",
    "LINE",
    "X",
    "Instagram",
    "Tiktok",
]

# ==========================================
# Mean table
# ==========================================

heat = (
    df
    .groupby("Day")[apps]
    .mean()
    .reindex(days)
)

# ==========================================
# Figure
# ==========================================

fig, ax = plt.subplots(figsize=(11,6))

fig.patch.set_facecolor("#FAFAF8")
ax.set_facecolor("#F5F5F2")

im = ax.imshow(
    heat.values,
    cmap="YlOrRd",
    aspect="auto"
)

# ==========================================
# Tick
# ==========================================

ax.set_xticks(np.arange(len(apps)))
ax.set_xticklabels(
    apps,
    fontsize=11,
    rotation=30,
    ha="right"
)

ax.set_yticks(np.arange(len(days)))
ax.set_yticklabels(
    days,
    fontsize=12,
    fontweight="bold"
)

# ==========================================
# Value
# ==========================================

for i in range(len(days)):
    for j in range(len(apps)):

        value = heat.iloc[i,j]

        ax.text(
            j,
            i,
            f"{value:.2f}",
            ha="center",
            va="center",
            fontsize=9,
            color=(
                "white"
                if value > heat.values.max()/2
                else "black"
            )
        )

# ==========================================
# Color Bar
# ==========================================

cbar = fig.colorbar(
    im,
    ax=ax
)

cbar.set_label(
    "Average Hours / Day",
    fontsize=11
)

# ==========================================
# Title
# ==========================================

fig.text(
    .12,
    .965,
    "Average App Usage by Weekday",
    fontsize=18,
    weight="bold"
)

fig.text(
    .12,
    .925,
    "May–June 2025",
    fontsize=10,
    color="gray"
)

plt.tight_layout(rect=[0,0,1,.91])

plt.savefig(
    "weekday_heatmap.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

plt.show()