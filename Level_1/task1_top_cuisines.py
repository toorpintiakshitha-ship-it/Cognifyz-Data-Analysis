import pandas as pd
import matplotlib.pyplot as plt
import os

# Find project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load dataset
df = pd.read_csv(os.path.join(BASE_DIR, "Dataset .csv"))

print("\n===== COGNIFYZ DATA ANALYSIS =====")
print("TASK 1: TOP CUISINES")
print("Total restaurants:", len(df))

# Count cuisines
cuisine_counts = (
    df["Cuisines"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
    .value_counts()
)

# Find top 3 cuisines
top_3 = cuisine_counts.head(3)

# Calculate percentage
percentages = (top_3 / len(df)) * 100

# Create result table
result = pd.DataFrame({
    "Cuisine": top_3.index,
    "Restaurant Count": top_3.values,
    "Percentage": percentages.round(2).values
})

print("\nTOP 3 CUISINES")
print(result.to_string(index=False))

# Create output directories
chart_dir = os.path.join(BASE_DIR, "outputs", "charts")
report_dir = os.path.join(BASE_DIR, "outputs", "reports")

os.makedirs(chart_dir, exist_ok=True)
os.makedirs(report_dir, exist_ok=True)

# Create chart
plt.figure(figsize=(10, 6))
bars = plt.bar(top_3.index, top_3.values)

plt.title("Top 3 Most Common Cuisines")
plt.xlabel("Cuisine")
plt.ylabel("Number of Restaurants")
plt.bar_label(bars)
plt.tight_layout()

plt.savefig(os.path.join(chart_dir, "top_3_cuisines.png"))

# Save results
result.to_csv(
    os.path.join(report_dir, "top_3_cuisines.csv"),
    index=False
)

print("\nChart saved successfully!")
print("Report saved successfully!")
print("TASK 1 COMPLETED!")
