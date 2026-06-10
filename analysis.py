# ============================================================
# E-Commerce Sales & Marketing Analytics
# Author: Tanvirul Islam
# Description: End-to-end analysis of e-commerce order data
#              covering revenue trends, channel performance,
#              regional insights, and product category analysis.
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
import os

warnings.filterwarnings("ignore")
os.makedirs("outputs", exist_ok=True)

# ── Style ────────────────────────────────────────────────────
plt.rcParams.update({
    "figure.facecolor": "#0d1117",
    "axes.facecolor":   "#161b22",
    "axes.edgecolor":   "#30363d",
    "axes.labelcolor":  "#c9d1d9",
    "axes.titlecolor":  "#f0f6fc",
    "xtick.color":      "#8b949e",
    "ytick.color":      "#8b949e",
    "text.color":       "#c9d1d9",
    "grid.color":       "#21262d",
    "grid.linestyle":   "--",
    "grid.alpha":       0.5,
    "font.family":      "DejaVu Sans",
})
ACCENT  = "#58a6ff"
PALETTE = ["#58a6ff", "#3fb950", "#f78166", "#d2a8ff", "#ffa657"]

# ── 1. LOAD & CLEAN ──────────────────────────────────────────
print("=" * 55)
print("  E-COMMERCE ANALYTICS  |  Tanvirul Islam")
print("=" * 55)

df = pd.read_csv("data/ecommerce_data.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["revenue"]    = (df["unit_price"] * df["quantity"] *
                    (1 - df["discount_pct"] / 100)).round(2)
df["month"]      = df["order_date"].dt.to_period("M")
df["month_name"] = df["order_date"].dt.strftime("%b %Y")

print(f"\n✔  Rows loaded      : {len(df):,}")
print(f"✔  Date range       : {df['order_date'].min().date()} → {df['order_date'].max().date()}")
print(f"✔  Null values      : {df.isnull().sum().sum()}")
print(f"✔  Total revenue    : ${df['revenue'].sum():,.2f}")
print(f"✔  Unique customers : {df['customer_id'].nunique():,}")
print(f"✔  Avg order value  : ${df['revenue'].mean():,.2f}\n")

# ── 2. KPI SUMMARY ───────────────────────────────────────────
total_revenue   = df["revenue"].sum()
total_orders    = len(df)
avg_order_value = df["revenue"].mean()
top_channel     = df.groupby("marketing_channel")["revenue"].sum().idxmax()
top_category    = df.groupby("product_category")["revenue"].sum().idxmax()
top_region      = df.groupby("customer_region")["revenue"].sum().idxmax()

print("── KPI SNAPSHOT ──────────────────────────────────")
print(f"  Total Revenue    : ${total_revenue:>10,.2f}")
print(f"  Total Orders     : {total_orders:>10,}")
print(f"  Avg Order Value  : ${avg_order_value:>10,.2f}")
print(f"  Top Channel      : {top_channel}")
print(f"  Top Category     : {top_category}")
print(f"  Top Region       : {top_region}")
print("──────────────────────────────────────────────────\n")

# ── 3. CHART 1 — Monthly Revenue Trend ───────────────────────
monthly = (df.groupby("month")["revenue"]
             .sum()
             .reset_index()
             .sort_values("month"))
monthly["month_str"] = monthly["month"].astype(str)

fig, ax = plt.subplots(figsize=(12, 5))
ax.fill_between(monthly["month_str"], monthly["revenue"],
                alpha=0.15, color=ACCENT)
ax.plot(monthly["month_str"], monthly["revenue"],
        color=ACCENT, linewidth=2.5, marker="o", markersize=6)

for _, row in monthly.iterrows():
    ax.annotate(f"${row['revenue']:,.0f}",
                xy=(row["month_str"], row["revenue"]),
                xytext=(0, 10), textcoords="offset points",
                ha="center", fontsize=7.5, color="#8b949e")

ax.set_title("Monthly Revenue Trend  (Jan – Aug 2024)",
             fontsize=14, fontweight="bold", pad=16)
ax.set_xlabel("Month", labelpad=8)
ax.set_ylabel("Revenue (USD)", labelpad=8)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(
    lambda x, _: f"${x:,.0f}"))
ax.tick_params(axis="x", rotation=30)
ax.grid(axis="y")
plt.tight_layout()
plt.savefig("outputs/01_monthly_revenue.png", dpi=150,
            bbox_inches="tight", facecolor=fig.get_facecolor())
plt.close()
print("  ✔  Chart 1 saved: 01_monthly_revenue.png")

# ── 4. CHART 2 — Revenue by Marketing Channel ────────────────
channel = (df.groupby("marketing_channel")["revenue"]
             .sum()
             .sort_values(ascending=True))

fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.barh(channel.index, channel.values,
               color=PALETTE[:len(channel)], edgecolor="none",
               height=0.55)
for bar, val in zip(bars, channel.values):
    ax.text(val + 200, bar.get_y() + bar.get_height() / 2,
            f"${val:,.0f}", va="center", fontsize=9, color="#c9d1d9")

ax.set_title("Revenue by Marketing Channel",
             fontsize=14, fontweight="bold", pad=16)
ax.set_xlabel("Total Revenue (USD)", labelpad=8)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(
    lambda x, _: f"${x:,.0f}"))
ax.grid(axis="x")
plt.tight_layout()
plt.savefig("outputs/02_channel_revenue.png", dpi=150,
            bbox_inches="tight", facecolor=fig.get_facecolor())
plt.close()
print("  ✔  Chart 2 saved: 02_channel_revenue.png")

# ── 5. CHART 3 — Revenue by Product Category ─────────────────
category = (df.groupby("product_category")
              .agg(revenue=("revenue", "sum"),
                   orders=("order_id", "count"))
              .sort_values("revenue", ascending=False)
              .reset_index())

fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.bar(category["product_category"], category["revenue"],
              color=PALETTE, edgecolor="none", width=0.55)
for bar, val in zip(bars, category["revenue"]):
    ax.text(bar.get_x() + bar.get_width() / 2, val + 300,
            f"${val:,.0f}", ha="center", fontsize=9, color="#c9d1d9")

ax.set_title("Revenue by Product Category",
             fontsize=14, fontweight="bold", pad=16)
ax.set_ylabel("Total Revenue (USD)", labelpad=8)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(
    lambda x, _: f"${x:,.0f}"))
ax.grid(axis="y")
plt.tight_layout()
plt.savefig("outputs/03_category_revenue.png", dpi=150,
            bbox_inches="tight", facecolor=fig.get_facecolor())
plt.close()
print("  ✔  Chart 3 saved: 03_category_revenue.png")

# ── 6. CHART 4 — Regional Breakdown (Pie) ────────────────────
region = df.groupby("customer_region")["revenue"].sum()

fig, ax = plt.subplots(figsize=(8, 7))
wedges, texts, autotexts = ax.pie(
    region.values,
    labels=region.index,
    autopct="%1.1f%%",
    colors=PALETTE,
    startangle=140,
    wedgeprops={"edgecolor": "#0d1117", "linewidth": 2},
    textprops={"color": "#c9d1d9"},
)
for at in autotexts:
    at.set_fontsize(10)
    at.set_color("#f0f6fc")
ax.set_title("Revenue Distribution by Region",
             fontsize=14, fontweight="bold", pad=16)
plt.tight_layout()
plt.savefig("outputs/04_regional_breakdown.png", dpi=150,
            bbox_inches="tight", facecolor=fig.get_facecolor())
plt.close()
print("  ✔  Chart 4 saved: 04_regional_breakdown.png")

# ── 7. CHART 5 — Device Type vs Category Heatmap ─────────────
heatmap_data = (df.groupby(["product_category", "device_type"])["revenue"]
                  .sum()
                  .unstack(fill_value=0))

fig, ax = plt.subplots(figsize=(9, 5))
sns.heatmap(heatmap_data, annot=True, fmt=",.0f",
            cmap="YlOrRd", linewidths=0.5,
            linecolor="#21262d", ax=ax,
            annot_kws={"size": 9})
ax.set_title("Revenue Heatmap: Category × Device Type",
             fontsize=14, fontweight="bold", pad=16)
ax.set_xlabel("Device Type", labelpad=8)
ax.set_ylabel("Product Category", labelpad=8)
plt.tight_layout()
plt.savefig("outputs/05_heatmap_category_device.png", dpi=150,
            bbox_inches="tight", facecolor=fig.get_facecolor())
plt.close()
print("  ✔  Chart 5 saved: 05_heatmap_category_device.png")

# ── 8. INSIGHT SUMMARY ───────────────────────────────────────
print("\n── DATA-DRIVEN INSIGHTS ──────────────────────────")

best_month = monthly.loc[monthly["revenue"].idxmax(), "month_str"]
worst_month = monthly.loc[monthly["revenue"].idxmin(), "month_str"]
mobile_rev  = df[df["device_type"] == "Mobile"]["revenue"].sum()
desktop_rev = df[df["device_type"] == "Desktop"]["revenue"].sum()
mobile_pct  = mobile_rev / (mobile_rev + desktop_rev) * 100

print(f"  📈 Best month    : {best_month} (${monthly['revenue'].max():,.2f})")
print(f"  📉 Slowest month : {worst_month} (${monthly['revenue'].min():,.2f})")
print(f"  📱 Mobile share  : {mobile_pct:.1f}% of total revenue")
print(f"  🏆 Top channel   : {top_channel}")
print(f"  🛍️  Top category  : {top_category}")
print(f"  🌎 Top region    : {top_region}")

discount_impact = df.groupby("discount_pct")["revenue"].mean()
print(f"\n  💡 Avg revenue at 0% discount  : ${discount_impact.get(0, 0):,.2f}")
print(f"  💡 Avg revenue at 10% discount : ${discount_impact.get(10, 0):,.2f}")
print(f"  💡 Avg revenue at 15% discount : ${discount_impact.get(15, 0):,.2f}")
print("\n  ✅ All 5 charts saved to /outputs/")
print("=" * 55)
