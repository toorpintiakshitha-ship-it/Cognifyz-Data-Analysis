import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(BASE_DIR, "Dataset .csv")

df = pd.read_csv(DATASET_PATH)

print("\n===== COGNIFYZ DATA ANALYSIS =====")
print("TASK 2: CITY ANALYSIS")

# Remove rows without city names
df = df.dropna(subset=["City"])
df["City"] = df["City"].astype(str).str.strip()

# 1. Count restaurants in each city
city_counts = df["City"].value_counts()

print("\nTOP 10 CITIES BY RESTAURANT COUNT")
print(city_counts.head(10).to_string())

# 2. Calculate average rating for each city
# A rating of 0 means the restaurant is not rated, so exclude it.
df["Aggregate rating"] = pd.to_numeric(
    df["Aggregate rating"], errors="coerce"
)

rated_df = df[df["Aggregate rating"] > 0]

city_ratings = (
    rated_df.groupby("City")
    .agg(
        Average_Rating=("Aggregate rating", "mean"),
        Rated_Restaurants=("Aggregate rating", "count")
    )
    .sort_values("Average_Rating", ascending=False)
)

city_ratings["Average_Rating"] = city_ratings["Average_Rating"].round(2)

print("\nCITY WITH HIGHEST RESTAURANT COUNT")
print(city_counts.head(1).to_string())

print("\nTOP 10 CITIES BY AVERAGE RATING")
print(city_ratings.head(10).to_string())

print("\nCITY WITH HIGHEST AVERAGE RATING")
print(city_ratings.head(1).to_string())

# Create output folders
chart_dir = os.path.join(BASE_DIR, "outputs", "charts")
report_dir = os.path.join(BASE_DIR, "outputs", "reports")

os.makedirs(chart_dir, exist_ok=True)
os.makedirs(report_dir, exist_ok=True)

# Save CSV reports
city_counts.rename_axis("City").reset_index(
    name="Restaurant_Count"
).to_csv(
    os.path.join(report_dir, "city_restaurant_counts.csv"),
    index=False
)

city_ratings.reset_index().to_csv(
    os.path.join(report_dir, "city_average_ratings.csv"),
    index=False
)

# Chart 1: Top 10 cities by restaurant count
plt.figure(figsize=(12, 6))
top_cities = city_counts.head(10)
bars = plt.bar(top_cities.index, top_cities.values)
plt.title("Top 10 Cities by Restaurant Count")
plt.xlabel("City")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45, ha="right")
plt.bar_label(bars)
plt.tight_layout()
plt.savefig(os.path.join(chart_dir, "top_10_cities.png"))
plt.close()

# Chart 2: Top 10 cities by average rating
plt.figure(figsize=(12, 6))
top_rated_cities = city_ratings.head(10)
bars = plt.bar(
    top_rated_cities.index,
    top_rated_cities["Average_Rating"]
)
plt.title("Top 10 Cities by Average Restaurant Rating")
plt.xlabel("City")
plt.ylabel("Average Rating")
plt.xticks(rotation=45, ha="right")
plt.bar_label(bars, fmt="%.2f")
plt.tight_layout()
plt.savefig(os.path.join(chart_dir, "top_10_city_ratings.png"))
plt.close()

print("\nCharts saved successfully!")
print("Reports saved successfully!")
print("TASK 2 COMPLETED!")
