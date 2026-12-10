import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(BASE_DIR, "Dataset .csv")

df = pd.read_csv(DATASET_PATH)

print("\n===== COGNIFYZ DATA ANALYSIS =====")
print("LEVEL 2 - TASK 4: RESTAURANT CHAINS")

# Group restaurants by name
chain_analysis = (
    df.groupby("Restaurant Name")
    .agg(
        Outlet_Count=("Restaurant ID", "nunique"),
        Average_Rating=("Aggregate rating", "mean"),
        Total_Votes=("Votes", "sum")
    )
    .reset_index()
)

# Identify chains with more than one outlet
chains = chain_analysis[chain_analysis["Outlet_Count"] > 1].copy()

chains["Average_Rating"] = chains["Average_Rating"].round(2)

# Sort by outlet count
top_chains = chains.sort_values(
    ["Outlet_Count", "Average_Rating"],
    ascending=[False, False]
)

print("\nTOP 10 RESTAURANT CHAINS BY OUTLET COUNT")
print(
    top_chains[
        ["Restaurant Name", "Outlet_Count", "Average_Rating", "Total_Votes"]
    ].head(10).to_string(index=False)
)

print("\nTOTAL UNIQUE RESTAURANT NAMES:", df["Restaurant Name"].nunique())
print("RESTAURANT CHAINS IDENTIFIED:", len(chains))

# Output folders
chart_dir = os.path.join(BASE_DIR, "outputs", "charts")
report_dir = os.path.join(BASE_DIR, "outputs", "reports")

os.makedirs(chart_dir, exist_ok=True)
os.makedirs(report_dir, exist_ok=True)

# Save complete chain report
top_chains.to_csv(
    os.path.join(report_dir, "restaurant_chain_analysis.csv"),
    index=False
)

# Chart 1: Top 10 chains by outlet count
top_10 = top_chains.head(10)

plt.figure(figsize=(12, 7))
bars = plt.barh(
    top_10["Restaurant Name"],
    top_10["Outlet_Count"]
)

plt.title("Top 10 Restaurant Chains by Number of Outlets")
plt.xlabel("Number of Outlets")
plt.ylabel("Restaurant Chain")
plt.gca().invert_yaxis()
plt.bar_label(bars)
plt.tight_layout()

plt.savefig(
    os.path.join(chart_dir, "top_10_restaurant_chains.png")
)
plt.close()

# Chart 2: Average ratings of top chains
plt.figure(figsize=(12, 7))
bars = plt.barh(
    top_10["Restaurant Name"],
    top_10["Average_Rating"]
)

plt.title("Average Ratings of Top 10 Restaurant Chains")
plt.xlabel("Average Rating")
plt.ylabel("Restaurant Chain")
plt.gca().invert_yaxis()
plt.bar_label(bars, fmt="%.2f")
plt.tight_layout()

plt.savefig(
    os.path.join(chart_dir, "restaurant_chain_ratings.png")
)
plt.close()

print("\nCharts saved successfully!")
print("Reports saved successfully!")
print("LEVEL 2 TASK 4 COMPLETED!")
