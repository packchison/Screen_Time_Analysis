import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import rcParams

rcParams["font.family"] = "Yu Gothic"
rcParams["axes.unicode_minus"] = False
may = pd.read_csv("ScreenAnalyze5.csv")
jun = pd.read_csv("ScreenAnalyze6.csv")

for df in [may, jun]:

    df.replace(r"\(.*?\)", "", regex=True, inplace=True)

    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

df = pd.concat([may, jun], ignore_index=True)

apps = [
    "YouTube",
    "LINE",
    "X",
    "Tiktok",
    "Instagram",
]

means = df[apps].mean()
means = means.sort_values()
palette = {
    "YouTube":"#E8453C",
    "LINE":"#06C755",
    "X":"#1A1A2E",
    "Tiktok":"#010101",
    "Instagram":"#C13584",
}
colors = [palette[a] for a in means.index]
fig, ax = plt.subplots(figsize=(10,6))

fig.patch.set_facecolor("#FAFAF8")
ax.set_facecolor("#F5F5F2")

bars = ax.barh(
    means.index,
    means.values,
    color=colors,
    edgecolor="none",
    height=.6
)

for bar in bars:

    width = bar.get_width()

    ax.text(
        width+0.05,
        bar.get_y()+bar.get_height()/2,
        f"{width:.2f} h",
        va="center",
        fontsize=11
    )


overall = means.mean()

ax.axvline(
    overall,
    color="#666666",
    linestyle="--",
    linewidth=1.5,
    label=f"Overall Mean ({overall:.2f} h)"
)


ax.grid(
    axis="x",
    linestyle="--",
    alpha=.3
)

ax.set_axisbelow(True)

ax.set_xlabel(
    "Average Usage Time (hours/day)",
    fontsize=12
)

ax.tick_params(
    axis="y",
    labelsize=12
)

ax.tick_params(
    axis="x",
    labelsize=11
)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)


fig.text(
    .12,
    .965,
    "Average Daily Usage Time by Application",
    fontsize=18,
    weight="bold"
)

fig.text(
    .12,
    .925,
    "Combined data from May–June 2025",
    fontsize=10,
    color="gray"
)

ax.legend(frameon=False)

plt.tight_layout(rect=[0,0,1,.91])

plt.savefig(
    "app_average_ranking.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

plt.show()