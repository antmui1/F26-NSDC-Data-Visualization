from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

# Do countries with higher primary completion rates also tend to have higher upper-secondary completion rates?

data = pd.read_csv("data/week-5/1779962350-wide_2026_apr_v2.csv", encoding="latin-1", low_memory=False)

# Filter to year == 2022 and category == "Total". Keep multiple countries for this comparison.
plot_data = data[(data["year"] == 2022) & (data["category"] == "Total")]
plot_data = plot_data.dropna(subset=["comp_prim_v2_m", "comp_upsec_v2_m", "income_group"])
print(plot_data[["country", "year", "category", "comp_prim_v2_m", "comp_upsec_v2_m", "income_group"]])

# Use comp_prim_v2_m for the x-axis and comp_upsec_v2_m for the y-axis
x = plot_data["comp_prim_v2_m"] 
y = plot_data["comp_upsec_v2_m"] 

# Check whether any country has multiple survey records. If so, select one survey per country and explain your choice.
# Each dot should represent one country.

plt.scatter(x,y)
plt.xlabel("Primary School Completion Rate (%)")
plt.ylabel("Upper-secondary School Completion Rate (%)")
plt.title("Primary vs Upper-secondary School Completion Rates, 2022")

# Optionally, color the dots using income_group.
categorical_series = plot_data["income_group"].astype('category')
plt.scatter(x, y, c=categorical_series.cat.codes)
plt.legend(handles=plt.scatter(x, y, c=categorical_series.cat.codes).legend_elements()[0], labels=categorical_series.cat.categories)
plt.show()

# Describe the relationship and identify any countries that stand out.