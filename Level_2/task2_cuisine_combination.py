import pandas as pd
import matplotlib.pyplot as plt
from itertools import combinations
from collections import Counter
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(BASE_DIR, "Dataset .csv")

df = pd.read_csv(DATASET_PATH)

print("\n===== COGNIFYZ DATA ANALYSIS =====")
print("LEVEL 2 - TASK 2: CUISINE COMBINATION")

# Extract cuisine combinations from each restaurant
combination_counts = Counter()

for cuisines in df["Cuisines"].dropna():
    cuisine_list = sorted(set(
        cuisine.strip() for cuisine in cuisines.split(",")
        if cuisine.strip()
    ))

    if len(cuisine_list) >= 2:
        for pair in combinations(cuisine_list, 2):
            combination_counts[pair] += 1

# Convert results into a DataFrame
result = pd.DataFrame(
    [
        {
            "Cuisine Combination": " + ".join(pair),
            "Restaurant Count": count
        }
        for pair, count in combination_counts.most_common()
    ]
)

print("\nTOP 10 CUISINE COMBINATIONS")
print(result.head(10).to_string(index=False))

# Output folders
chart_dir = os.path.join(BASE_DIR, "outputs", "charts")
report_dir = os.path.join(BASE_DIR, "outputs", "reports")

os.makedirs(chart_dir, exist_ok=True)
os.makedirs(report_dir, exist_ok=True)

# Save complete CSV report
result.to_csv(
    os.path.join(report_dir, "cuisine_combinations.csv"),
    index=False
)

# Create chart for top 10 combinations
top_10 = result.head(10)

plt.figure(figsize=(12, 7))
bars = plt.barh(
    top_10["Cuisine Combination"],
    top_10["Restaurant Count"]
)

plt.title("Top 10 Restaurant Cuisine Combinations")
plt.xlabel("Number of Restaurants")
plt.ylabel("Cuisine Combination")
plt.gca().invert_yaxis()
plt.bar_label(bars)
plt.tight_layout()

plt.savefig(
    os.path.join(chart_dir, "top_10_cuisine_combinations.png")
)
plt.close()

print("\nChart saved successfully!")
print("Report saved successfully!")
print("LEVEL 2 TASK 2 COMPLETED!")
