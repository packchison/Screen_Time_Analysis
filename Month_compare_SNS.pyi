import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import rcParams
import numpy as np

# -------------------------------
# フォント
# -------------------------------

rcParams["font.family"] = "Yu Gothic"
rcParams["axes.unicode_minus"] = False

# -------------------------------
# 読み込み
# -------------------------------

may = pd.read_csv("ScreenAnalyze5.csv")
jun = pd.read_csv("ScreenAnalyze6.csv")

# カッコ内削除
may = may.replace(r"\(.*?\)", "", regex=True)
jun = jun.replace(r"\(.*?\)", "", regex=True)

# 数値化
for df in [may, jun]:
    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="ignore")

# -------------------------------
# 統計量
# -------------------------------

months = ["May", "June"]

sum_mean = [
    may["Sum"].mean(),
    jun["Sum"].mean()
]

sum_std = [
    may["Sum"].std(),
    jun["Sum"].std()
]

sns_mean = [
    may["SNS"].mean(),
    jun["SNS"].mean()
]

sns_std = [
    may["SNS"].std(),
    jun["SNS"].std()
]

# -------------------------------
# デザイン
# -------------------------------

bg = "#FAFAF8"
axes_bg = "#F5F5F2"

fig, ax = plt.subplots(figsize=(9,6))

fig.patch.set_facecolor(bg)
ax.set_facecolor(axes_bg)

x = np.arange(2)
width = 0.36

color_sum = "#4E79A7"
color_sns = "#E15759"

# -------------------------------
# 棒グラフ
# -------------------------------

bars1 = ax.bar(
    x-width/2,
    sum_mean,
    width,
    color=color_sum,
    yerr=sum_std,
    capsize=6,
    label="Screen Time"
)

bars2 = ax.bar(
    x+width/2,
    sns_mean,
    width,
    color=color_sns,
    yerr=sns_std,
    capsize=6,
    label="SNS"
)

# -------------------------------
# 値表示
# -------------------------------

for bars in [bars1, bars2]:
    for b in bars:
        h = b.get_height()

        ax.text(
            b.get_x()+b.get_width()/2,
            h+0.15,
            f"{h:.2f}",
            ha="center",
            fontsize=11
        )

# -------------------------------
# 軸
# -------------------------------

ax.set_xticks(x)
ax.set_xticklabels(months, fontsize=13)

ax.set_ylabel("Hours / Day", fontsize=12)

ax.grid(
    axis="y",
    linestyle="--",
    alpha=.35
)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# -------------------------------
# タイトル
# -------------------------------

fig.text(
    .12,
    .96,
    "Monthly Average Screen Time",
    fontsize=18,
    weight="bold"
)

fig.text(
    .12,
    .92,
    "Comparison between May and June",
    fontsize=11,
    color="gray"
)

ax.legend()

plt.tight_layout(rect=[0,0,1,.90])

plt.savefig(
    "month_compare.png",
    dpi=300,
    facecolor=fig.get_facecolor(),
    bbox_inches="tight"
)

plt.show()