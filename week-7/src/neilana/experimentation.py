from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv("data/week-5/1779962350-wide_2026_apr_v2.csv", encoding="latin-1", low_memory=False)

plot_data = data[(data["country"] == "Afghanistan") & (data["category"] == "Total")]

plot_data = data[(data["country"] == "Afghanistan") & (data["year"] == 2022) & (data["survey"] == "MICS") & (data["category"] == "Sex")
]
plot_data = plot_data.dropna(subset=["sex", "comp_prim_v2_m"])

x = plot_data["sex"]
y = plot_data["comp_prim_v2_m"] * 100

plt.bar(x, y)
plt.xlabel("Sex")
plt.ylabel("Primary school completion rate (%)")
plt.title("Primary School Completion by Sex, Afghanistan, 2022")
plt.ylim(0, 100)
plt.show()