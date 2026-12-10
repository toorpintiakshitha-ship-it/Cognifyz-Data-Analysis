import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(BASE_DIR, "Dataset .csv")

df = pd.read_csv(DATASET_PATH)

print("\n===== COGNIFYZ DATA ANALYSIS =====")
print("LEVEL 2 - TASK 1: RESTAURANT RATINGS")

ratings = pd.to_numeric(df["Aggregate rating"], errors="coerce")
valid_ratings = ratings[ratings > 0]

print("\nTOTAL RESTAURANTS:", len(df))
print("RATED RESTAURANTS:", len(valid_ratings))
print("AVERAGE RATING:", round(valid_ratings.mean(), 2))
print("MEDIAN RATING:", round(valid_ratings.median(), 2))
print("MOST COMMON RATING:", valid_ratings.mode().iloc[0])

# Rating distribution
rating_counts = valid_ratings.value_counts().sort_index()

print("\nRATING DISTRIBUTION")
print(rating_counts.to_string())

# Rating text distribution
rating_text_counts = df["Rating text"].value_counts()

print("\nRATING CATEGORY DISTRIBUTION")
print(rating_text_counts.to_string())

# Output folders
chart_dir = os.path.join(BASE_DIR, "outputs", "charts")
report_dir = os.path.join(BASE_DIR, "outputs", "reports")

os.makedirs(chart_dir, exist_ok=True)
os.makedirs(report_dir, exist_ok=True)

# Save reports
rating_counts.rename_axis("Rating").reset_index(
    name="Restaurant Count"
).to_csv(
    os.path.join(report_dir, "restaurant_rating_distribution.csv"),
    index=False
)

rating_text_counts.rename_axis("Rating Category").reset_index(
    name="Restaurant Count"
).to_csv(
    os.path.join(report_dir, "rating_category_distribution.csv"),
    index=False
)

# Chart 1: Rating distribution
plt.figure(figsize=(10, 6))
bars = plt.bar(rating_counts.index.astype(str), rating_counts.values)
plt.title("Restaurant Rating Distribution")
plt.xlabel("Aggregate Rating")
plt.ylabel("Number of Restaurants")
plt.bar_label(bars)
plt.tight_layout()
plt.savefig(os.path.join(chart_dir, "restaurant_rating_distribution.png"))
plt.close()

# Chart 2: Rating category distribution
plt.figure(figsize=(10, 6))
bars = plt.bar(rating_text_counts.index, rating_text_counts.values)
plt.title("Restaurant Rating Categories")
plt.xlabel("Rating Category")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=30, ha="right")
plt.bar_label(bars)
plt.tight_layout()
plt.savefig(os.path.join(chart_dir, "rating_category_distribution.png"))
plt.close()

print("\nCharts saved successfully!")
print("Reports saved successfully!")
print("LEVEL 2 TASK 1 COMPLETED!")
