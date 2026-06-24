import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

df = pd.read_csv("data/wa_employment.csv", parse_dates=["date"])
os.makedirs("analysis/charts", exist_ok=True)

print("=== WA EMPLOYMENT TRENDS ANALYSIS (2019-2024) ===\n")

# --- 1. Overview ---
total_latest = df[df["date"] == df["date"].max()]["employed_thousands"].sum()
total_earliest = df[df["date"] == df["date"].min()]["employed_thousands"].sum()
growth = (total_latest - total_earliest) / total_earliest * 100

print(f"Period:           {df['date'].min().date()} to {df['date'].max().date()}")
print(f"Total employed (latest quarter):  {total_latest:,.1f}k")
print(f"Total growth since 2019 Q1:       {growth:+.1f}%")

# --- 2. Total WA employment over time ---
total_by_q = df.groupby("date")["employed_thousands"].sum().reset_index()
total_by_q["qoq_change"] = total_by_q["employed_thousands"].pct_change() * 100

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(total_by_q["date"], total_by_q["employed_thousands"], color="#2563eb", linewidth=2.5, marker="o", markersize=4)
ax.fill_between(total_by_q["date"], total_by_q["employed_thousands"], alpha=0.1, color="#2563eb")
ax.axvspan(pd.Timestamp("2020-04-01"), pd.Timestamp("2020-10-01"), alpha=0.12, color="red", label="COVID-19 impact")
ax.set_title("Total WA Employment (2019-2024)", fontsize=14, fontweight="bold")
ax.set_ylabel("Employed (thousands)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}k"))
ax.legend()
plt.tight_layout()
plt.savefig("analysis/charts/total_employment.png", dpi=150)
plt.close()

# --- 3. Industry breakdown - latest quarter ---
latest = df[df["date"] == df["date"].max()].sort_values("employed_thousands", ascending=False)
print("\n--- Industry Employment (Latest Quarter) ---")
for _, row in latest.iterrows():
    share = row["employed_thousands"] / total_latest * 100
    print(f"  {row['industry']:<40} {row['employed_thousands']:>6.1f}k  ({share:.1f}%)")

fig, ax = plt.subplots(figsize=(10, 7))
ax.barh(latest["industry"], latest["employed_thousands"], color="#16a34a", alpha=0.85)
ax.set_title("WA Employment by Industry (2024 Q4)", fontsize=14, fontweight="bold")
ax.set_xlabel("Employed (thousands)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.0f}k"))
plt.tight_layout()
plt.savefig("analysis/charts/industry_breakdown.png", dpi=150)
plt.close()

# --- 4. Industry growth since 2019 (pivot table) ---
pivot = df.pivot_table(index="date", columns="industry", values="employed_thousands")
growth_df = ((pivot.iloc[-1] - pivot.iloc[0]) / pivot.iloc[0] * 100).sort_values(ascending=False).reset_index()
growth_df.columns = ["industry", "growth_pct"]

print("\n--- Industry Growth Since 2019 Q1 ---")
for _, row in growth_df.iterrows():
    bar = "+" * int(abs(row["growth_pct"]) / 3) if row["growth_pct"] > 0 else "-" * int(abs(row["growth_pct"]) / 3)
    print(f"  {row['industry']:<40} {row['growth_pct']:>+6.1f}%  {bar}")

colors = ["#16a34a" if x >= 0 else "#dc2626" for x in growth_df["growth_pct"]]
fig, ax = plt.subplots(figsize=(10, 7))
ax.barh(growth_df["industry"], growth_df["growth_pct"], color=colors, alpha=0.85)
ax.axvline(0, color="black", linewidth=0.8)
ax.set_title("WA Industry Employment Growth: 2019 vs 2024", fontsize=14, fontweight="bold")
ax.set_xlabel("Growth (%)")
plt.tight_layout()
plt.savefig("analysis/charts/industry_growth.png", dpi=150)
plt.close()

# --- 5. COVID impact - worst hit industries ---
pre_covid = df[df["date"] == pd.Timestamp("2020-01-01")].set_index("industry")["employed_thousands"]
covid_trough = df[df["date"] == pd.Timestamp("2020-07-01")].set_index("industry")["employed_thousands"]
covid_impact = ((covid_trough - pre_covid) / pre_covid * 100).sort_values()

print("\n--- COVID Impact (2020 Q1 to Q3) ---")
for industry, pct in covid_impact.items():
    print(f"  {industry:<40} {pct:>+6.1f}%")

# --- 6. Fastest growing industries (2022-2024) ---
recent = df[df["date"] >= pd.Timestamp("2022-01-01")]
recent_pivot = recent.pivot_table(index="date", columns="industry", values="employed_thousands")
recent_growth = ((recent_pivot.iloc[-1] - recent_pivot.iloc[0]) / recent_pivot.iloc[0] * 100).sort_values(ascending=False)

print("\n--- Fastest Growing Industries (2022-2024) ---")
for industry, pct in recent_growth.items():
    print(f"  {industry:<40} {pct:>+6.1f}%")

print("\nCharts saved to analysis/charts/")
