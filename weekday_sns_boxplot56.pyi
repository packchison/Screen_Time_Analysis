import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
from matplotlib import rcParams

# ============================
# フォント
# ============================

rcParams["font.family"] = "Yu Gothic"
rcParams["axes.unicode_minus"] = False

# ============================
# CSV読み込み
# ============================

may = pd.read_csv("ScreenAnalyze5.csv")
jun = pd.read_csv("ScreenAnalyze6.csv")

# カッコ内削除
for df in [may, jun]:
    df.replace(r"\(.*?\)", "", regex=True, inplace=True)

    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="ignore")

# 合体
df = pd.concat([may, jun], ignore_index=True)

# ============================
# 曜日順
# ============================

order = [
    "Mon",
    "Tue",
    "Wed",
    "Thu",
    "Fri",
    "Sat",
    "Sun"
]

# 曜日ごとのSNSデータ
data = [
    df[df["Day"] == day]["SNS"].dropna()
    for day in order
]

means = [
    d.mean()
    for d in data
]

maximums = [
    d.max()
    for d in data
]

# ============================
# デザイン
# ============================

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

# ============================
# 生データ
# ============================

rng = np.random.default_rng(42)

for i, d in enumerate(data):

    jitter = rng.uniform(
        -0.18,
        0.18,
        len(d)
    )

    ax.scatter(
        d,
        positions[i]+jitter,
        s=28,
        alpha=.35,
        color=colors[i],
        zorder=2
    )

# ============================
# 箱ひげ図
# ============================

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

# ============================
# 平均
# ============================

for i, m in enumerate(means):

    ax.scatter(
        m,
        positions[i],
        marker="D",
        s=60,
        color="white",
        edgecolors=colors[i],
        linewidth=2,
        zorder=5
    )

# ============================
# 最大値表示
# ============================

for i, m in enumerate(maximums):

    ax.annotate(
        f"{m:.1f}h",
        xy=(m, positions[i]),
        xytext=(m+.15, positions[i]),
        fontsize=9,
        color="#666666",
        va="center",
        arrowprops=dict(
            arrowstyle="-",
            color="#BBBBBB"
        )
    )

# ============================
# 軸
# ============================

ax.set_yticks(positions)
ax.set_yticklabels(
    order,
    fontsize=12,
    fontweight="bold"
)

ax.set_xlabel(
    "SNS Usage (hours/day)",
    fontsize=12
)

ax.xaxis.set_major_locator(
    ticker.MultipleLocator(1)
)

ax.xaxis.set_minor_locator(
    ticker.MultipleLocator(.5)
)

ax.grid(
    which="major",
    axis="x",
    linestyle="--",
    alpha=.5
)

ax.grid(
    which="minor",
    axis="x",
    linestyle=":",
    alpha=.25
)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ============================
# タイトル
# ============================

fig.text(
    .12,
    .965,
    "Distribution of SNS Usage by Weekday",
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
    "weekday_sns_boxplot.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

plt.show()