import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(BASE_DIR, "Dataset .csv")

df = pd.read_csv(DATASET_PATH)

print("\n===== COGNIFYZ DATA ANALYSIS =====")
print("TASK 4: ONLINE DELIVERY ANALYSIS")

# Count online delivery availability
delivery_counts = df["Has Online delivery"].value_counts()

total = len(df)
percentages = (delivery_counts / total) * 100

result = pd.DataFrame({
    "Online Delivery": delivery_counts.index,
    "Restaurant Count": delivery_counts.values,
    "Percentage": percentages.round(2).values
})

print("\nONLINE DELIVERY DISTRIBUTION")
print(result.to_string(index=False))

# Average rating comparison
df["Aggregate rating"] = pd.to_numeric(
    df["Aggregate rating"], errors="coerce"
)

rating_comparison = (
    df.groupby("Has Online delivery")["Aggregate rating"]
    .agg(["mean", "count"])
    .reset_index()
)

rating_comparison.columns = [
    "Online Delivery", "Average Rating", "Restaurant Count"
]

rating_comparison["Average Rating"] = (
    rating_comparison["Average Rating"].round(2)
)

print("\nAVERAGE RATING COMPARISON")
print(rating_comparison.to_string(index=False))

# Output folders
chart_dir = os.path.join(BASE_DIR, "outputs", "charts")
report_dir = os.path.join(BASE_DIR, "outputs", "reports")

os.makedirs(chart_dir, exist_ok=True)
os.makedirs(report_dir, exist_ok=True)

# Save CSV reports
result.to_csv(
    os.path.join(report_dir, "online_delivery_distribution.csv"),
    index=False
)

rating_comparison.to_csv(
    os.path.join(report_dir, "online_delivery_ratings.csv"),
    index=False
)

# Chart 1: Online delivery distribution
plt.figure(figsize=(8, 6))
bars = plt.bar(
    result["Online Delivery"].astype(str),
    result["Restaurant Count"]
)

plt.title("Online Delivery Availability")
plt.xlabel("Online Delivery")
plt.ylabel("Number of Restaurants")
plt.bar_label(bars)
plt.tight_layout()

plt.savefig(
    os.path.join(chart_dir, "online_delivery_distribution.png")
)
plt.close()

# Chart 2: Average rating comparison
plt.figure(figsize=(8, 6))
bars = plt.bar(
    rating_comparison["Online Delivery"].astype(str),
    rating_comparison["Average Rating"]
)

plt.title("Average Rating: Online Delivery vs No Online Delivery")
plt.xlabel("Online Delivery")
plt.ylabel("Average Rating")
plt.bar_label(bars, fmt="%.2f")
plt.tight_layout()

plt.savefig(
    os.path.join(chart_dir, "online_delivery_ratings.png")
)
plt.close()

print("\nCharts saved successfully!")
print("Reports saved successfully!")
print("TASK 4 COMPLETED!")
