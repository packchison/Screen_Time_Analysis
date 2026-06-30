import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.ticker as ticker
import numpy as np
from matplotlib import rcParams
from matplotlib.font_manager import FontProperties

# ── フォント設定（日本語対応） ─────────────────────────────────────────────
rcParams["font.family"] = "Noto Sans CJK JP"
rcParams["axes.unicode_minus"] = False
rcParams["font.family"] = "Yu Gothic"

# ── データ読み込み・クリーニング ───────────────────────────────────────────
df = pd.read_csv("ScreenAnalyze5.csv")
df = df.replace(r"\(.*?\)", "", regex=True)        # カッコ内を除去
df = df.apply(lambda col: pd.to_numeric(col, errors="coerce") if col.dtype == object else col)

APPS = ["YouTube", "LINE", "X", "TikTok", "Instagram"]
# TikTokの列名が元データと一致するよう確認
actual_cols = {c.lower(): c for c in df.columns}
APPS = [actual_cols.get(a.lower(), a) for a in APPS]

df_apps = df[APPS].copy()

# ── カラーパレット（落ち着いたプロ仕様） ──────────────────────────────────
PALETTE = {
    "YouTube":   "#E8453C",   # YouTube レッド
    "LINE":      "#06C755",   # LINE グリーン
    "X":         "#1A1A2E",   # X ブラック（ダークネイビー）
    "TikTok":    "#010101",   # TikTok ブラック → 少し明るく
    "Instagram": "#C13584",   # Instagram パープル
}
# 実際の列名に対応
palette = {col: PALETTE.get(col, "#888888") for col in APPS}
COLORS = [palette[a] for a in APPS]

# 視認性のためにやや透明に
ALPHA_BOX  = 0.55
ALPHA_STRIP= 0.35

# ── 統計値計算 ─────────────────────────────────────────────────────────────
means    = df_apps.mean()
medians  = df_apps.median()
maximums = df_apps.max()

# ── レイアウト設定 ─────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(13, 7))
fig.patch.set_facecolor("#FAFAF8")
ax.set_facecolor("#F5F5F2")

n = len(APPS)
positions = np.arange(1, n + 1)

# ── ストリッププロット（生データ点） ──────────────────────────────────────
rng = np.random.default_rng(42)
for i, app in enumerate(APPS):
    y_vals = df_apps[app].dropna().values
    x_jitter = rng.uniform(-0.18, 0.18, size=len(y_vals))
    ax.scatter(
        y_vals, positions[i] + x_jitter,
        color=COLORS[i], alpha=ALPHA_STRIP,
        s=28, zorder=2, linewidths=0
    )

# ── 箱ひげ図（patch_artist で塗りつぶし） ─────────────────────────────────
bp = ax.boxplot(
    [df_apps[a].dropna().values for a in APPS],
    positions=positions,
    vert=False,
    patch_artist=True,
    widths=0.45,
    showfliers=False,          # 外れ値はストリップで表示済み
    whiskerprops=dict(linewidth=1.4, color="#555555"),
    capprops=dict(linewidth=1.8, color="#555555"),
    medianprops=dict(linewidth=2.2, color="white", zorder=5),
    boxprops=dict(linewidth=1.2),
    zorder=3,
)
for patch, color in zip(bp["boxes"], COLORS):
    patch.set_facecolor(color)
    patch.set_alpha(ALPHA_BOX)

# ── 平均値（ダイヤモンドマーカー） ───────────────────────────────────────
for i, app in enumerate(APPS):
    ax.scatter(
        means[app], positions[i],
        marker="D", color="white", edgecolors=COLORS[i],
        s=60, linewidths=1.8, zorder=6,
        label="平均" if i == 0 else "_nolegend_"
    )

# ── グリッド（背景） ──────────────────────────────────────────────────────
ax.xaxis.set_major_locator(ticker.MultipleLocator(1))
ax.xaxis.set_minor_locator(ticker.MultipleLocator(0.5))
ax.grid(which="major", axis="x", linestyle="--", linewidth=0.7,
        color="#CCCCCC", alpha=0.9, zorder=1)
ax.grid(which="minor", axis="x", linestyle=":",  linewidth=0.4,
        color="#DDDDDD", alpha=0.7, zorder=1)
ax.set_axisbelow(True)

# ── 軸設定 ────────────────────────────────────────────────────────────────
ax.set_yticks(positions)
ax.set_yticklabels(APPS, fontsize=13, fontweight="bold")
ax.set_xlabel("利用時間（時間 / 日）", fontsize=12, labelpad=10, color="#333333")
ax.tick_params(axis="x", labelsize=11, colors="#444444")
ax.tick_params(axis="y", length=0)
ax.set_xlim(left=-0.1)

# 右・上の枠を非表示
for spine in ["top", "right"]:
    ax.spines[spine].set_visible(False)
ax.spines["left"].set_linewidth(0.5)
ax.spines["bottom"].set_linewidth(0.8)
ax.spines["bottom"].set_color("#AAAAAA")
ax.spines["left"].set_color("#AAAAAA")

# ── 最大値アノテーション ──────────────────────────────────────────────────
for i, app in enumerate(APPS):
    xmax = maximums[app]
    ax.annotate(
        f"最大 {xmax:.1f}h",
        xy=(xmax, positions[i]),
        xytext=(xmax + 0.15, positions[i]),
        fontsize=8.5, color="#666666",
        va="center",
        arrowprops=dict(arrowstyle="-", color="#AAAAAA", lw=0.8)
    )

# ── 凡例（カスタム） ─────────────────────────────────────────────────────
mean_marker = plt.scatter([], [], marker="D", color="white",
                          edgecolors="#555555", s=55, linewidths=1.8,
                          label="平均値")
median_line = mpatches.Patch(facecolor="#888888", label="中央値（箱中の白線）")
box_patch   = mpatches.Patch(facecolor="#888888", alpha=0.5,
                              label="四分位範囲（IQR）")
dot_patch   = plt.scatter([], [], color="#888888", alpha=0.5, s=20,
                          label="実データ点（ジッター付き）")

legend = ax.legend(
    handles=[mean_marker, median_line, box_patch, dot_patch],
    loc="lower right", fontsize=9.5,
    framealpha=0.92, edgecolor="#CCCCCC",
    facecolor="#FAFAF8",
    handlelength=1.6, handleheight=1.2,
    borderpad=0.8, labelspacing=0.6
)


# ── タイトル・サブタイトル ────────────────────────────────────────────────
fig.text(
    0.13, 0.97,
    "アプリ別スクリーンタイム分布",
    fontsize=17, fontweight="bold", va="top", color="#1A1A1A"
)
fig.text(
    0.13, 0.91,
    "2025年5月3日〜31日（n=29日）　横軸：1日あたり利用時間（h）",
    fontsize=10, va="top", color="#666666"
)

plt.tight_layout(rect=[0, 0, 1, 0.90])
plt.savefig("screen_time_boxplot.png", dpi=180, bbox_inches="tight",
            facecolor=fig.get_facecolor())
print("saved: screen_time_boxplot.png")
plt.show()