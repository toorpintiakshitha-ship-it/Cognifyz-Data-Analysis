import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(BASE_DIR, "Dataset .csv")

df = pd.read_csv(DATASET_PATH)

print("\n===== COGNIFYZ DATA ANALYSIS =====")
print("LEVEL 2 - TASK 3: GEOGRAPHIC ANALYSIS")

# Convert coordinates into numeric values
df["Latitude"] = pd.to_numeric(df["Latitude"], errors="coerce")
df["Longitude"] = pd.to_numeric(df["Longitude"], errors="coerce")

# Remove records without valid coordinates
geo_df = df.dropna(subset=["Latitude", "Longitude"]).copy()

print("\nTOTAL RESTAURANTS:", len(df))
print("RESTAURANTS WITH VALID COORDINATES:", len(geo_df))

# Restaurant count by city
city_counts = geo_df["City"].value_counts()

print("\nTOP 10 CITIES BY RESTAURANT COUNT")
print(city_counts.head(10).to_string())

# Restaurant count by locality
locality_counts = (
    geo_df.groupby(["City", "Locality"])
    .size()
    .reset_index(name="Restaurant Count")
    .sort_values("Restaurant Count", ascending=False)
)

print("\nTOP 10 RESTAURANT LOCALITIES")
print(locality_counts.head(10).to_string(index=False))

# Output folders
chart_dir = os.path.join(BASE_DIR, "outputs", "charts")
report_dir = os.path.join(BASE_DIR, "outputs", "reports")

os.makedirs(chart_dir, exist_ok=True)
os.makedirs(report_dir, exist_ok=True)

# Save CSV reports
city_counts.rename_axis("City").reset_index(
    name="Restaurant Count"
).to_csv(
    os.path.join(report_dir, "geographic_city_distribution.csv"),
    index=False
)

locality_counts.to_csv(
    os.path.join(report_dir, "geographic_locality_distribution.csv"),
    index=False
)

# Geographic scatter plot
plt.figure(figsize=(12, 7))

scatter = plt.scatter(
    geo_df["Longitude"],
    geo_df["Latitude"],
    c=geo_df["Aggregate rating"],
    cmap="viridis",
    alpha=0.5,
    s=12
)

plt.colorbar(scatter, label="Aggregate Rating")
plt.title("Geographic Distribution of Restaurants")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.tight_layout()

plt.savefig(
    os.path.join(chart_dir, "geographic_restaurant_distribution.png")
)
plt.close()

# Top 10 cities chart
top_cities = city_counts.head(10)

plt.figure(figsize=(12, 6))
bars = plt.bar(top_cities.index, top_cities.values)
plt.title("Top 10 Cities by Restaurant Count")
plt.xlabel("City")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45, ha="right")
plt.bar_label(bars)
plt.tight_layout()

plt.savefig(
    os.path.join(chart_dir, "geographic_top_cities.png")
)
plt.close()

print("\nCharts saved successfully!")
print("Reports saved successfully!")
print("LEVEL 2 TASK 3 COMPLETED!")
