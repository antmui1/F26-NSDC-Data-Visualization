from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

# How does upper-secondary school completion differ between rural and urban areas in a country of your choice?

data = pd.read_csv("data/week-5/1779962350-wide_2026_apr_v2.csv", encoding="latin-1", low_memory=False)

# Filter to your chosen country and category == "Location"
# Choose one year and one servey with upper-secondary completion data for both Rural and Urban groups

plot_data = data[(data["country"] == "Honduras") & (data["category"] == "Location")]
plot_data = plot_data.dropna(subset=["comp_upsec_v2_m"])
plot_data = plot_data.sort_values("year")
plot_data = plot_data[plot_data["year"] == 2024]
print(plot_data[["country", "location", "year", "comp_upsec_v2_m"]])

# Use location for the x-axis and comp_upsec_v2_m for the y-axis

x = plot_data["location"]
y = plot_data["comp_upsec_v2_m"] * 100

# Make two bars: one for Rural and one for Urban

plt.bar(x,y)
plt.xlabel("Location")
plt.ylabel("Upper-secondary School Completion Rate (%)")
plt.title("Upper-secondary School Completion by Location, Honduras 2024")
plt.ylim(0, 100)
plt.show()

# Compare the two groups. Which has the higher completion rate, and how large is the gap in percentage points?