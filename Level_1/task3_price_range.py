import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(BASE_DIR, "Dataset .csv")

df = pd.read_csv(DATASET_PATH)

print("\n===== COGNIFYZ DATA ANALYSIS =====")
print("TASK 3: PRICE RANGE DISTRIBUTION")

# Count restaurants in each price range
price_counts = df["Price range"].value_counts().sort_index()

# Calculate percentages
total = price_counts.sum()
percentages = (price_counts / total) * 100

result = pd.DataFrame({
    "Price Range": price_counts.index,
    "Restaurant Count": price_counts.values,
    "Percentage": percentages.round(2).values
})

print("\nPRICE RANGE DISTRIBUTION")
print(result.to_string(index=False))

# Identify most common price range
print("\nMOST COMMON PRICE RANGE")
print("Price Range:", price_counts.idxmax())
print("Restaurant Count:", price_counts.max())

# Output folders
chart_dir = os.path.join(BASE_DIR, "outputs", "charts")
report_dir = os.path.join(BASE_DIR, "outputs", "reports")

os.makedirs(chart_dir, exist_ok=True)
os.makedirs(report_dir, exist_ok=True)

# Save CSV report
result.to_csv(
    os.path.join(report_dir, "price_range_distribution.csv"),
    index=False
)

# Create chart
plt.figure(figsize=(9, 6))
bars = plt.bar(
    price_counts.index.astype(str),
    price_counts.values
)

plt.title("Restaurant Price Range Distribution")
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")
plt.bar_label(bars)
plt.tight_layout()

plt.savefig(
    os.path.join(chart_dir, "price_range_distribution.png")
)
plt.close()

print("\nChart saved successfully!")
print("Report saved successfully!")
print("TASK 3 COMPLETED!")
