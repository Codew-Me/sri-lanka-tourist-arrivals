# Draws the README charts from the cleaned arrivals data.
import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("images", exist_ok=True)
d = pd.read_csv("data/sri_lanka_tourist_arrivals_2024_2025.csv")
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

m = d.pivot_table(index="Month", columns="Year", values="Arrivals", aggfunc="sum").reindex(months)
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(months, m[2024] / 1000, color="#9db6e0", marker="o", label="2024")
ax.plot(months, m[2025] / 1000, color="#1a5fc0", marker="o", label="2025")
ax.set_ylim(0, 300)
ax.set_ylabel("Tourist arrivals (thousand)")
ax.set_title("Monthly tourist arrivals to Sri Lanka, 2024 vs 2025")
ax.legend(frameon=False)
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig("images/monthly_arrivals.png", dpi=150)
plt.close()

t = d.pivot_table(index="Country", columns="Year", values="Arrivals", aggfunc="sum", fill_value=0)
top = t.sort_values(2025, ascending=False).head(10).iloc[::-1]
fig, ax = plt.subplots(figsize=(9, 5))
y = range(len(top))
ax.barh([i + 0.2 for i in y], top[2024] / 1000, height=0.4, color="#9db6e0", label="2024")
ax.barh([i - 0.2 for i in y], top[2025] / 1000, height=0.4, color="#1a5fc0", label="2025")
ax.set_yticks(list(y))
ax.set_yticklabels(top.index)
ax.set_xlabel("Tourist arrivals (thousand)")
ax.set_title("Top 10 source markets in 2025")
ax.legend(frameon=False, loc="lower right")
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig("images/top_markets.png", dpi=150)
plt.close()
print("charts saved")
