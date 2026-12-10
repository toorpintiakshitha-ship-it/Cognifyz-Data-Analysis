
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Dataset .csv")

print("\n===== COGNIFYZ DATA ANALYSIS =====")
print("TASK 3: PRICE RANGE VS SERVICES")

# Analyze price range
print("\nPRICE RANGE DISTRIBUTION")
print(df["Price range"].value_counts().sort_index())

# Online delivery analysis
online_delivery = pd.crosstab(
    df["Price range"],
    df["Has Online delivery"]
)

print("\nONLINE DELIVERY BY PRICE RANGE")
print(online_delivery)

# Table booking analysis
table_booking = pd.crosstab(
    df["Price range"],
    df["Has Table booking"]
)

print("\nTABLE BOOKING BY PRICE RANGE")
print(table_booking)

# Create charts
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

online_delivery.plot(
    kind="bar",
    ax=axes[0],
    title="Online Delivery by Price Range"
)

table_booking.plot(
    kind="bar",
    ax=axes[1],
    title="Table Booking by Price Range"
)

axes[0].set_xlabel("Price Range")
axes[0].set_ylabel("Number of Restaurants")

axes[1].set_xlabel("Price Range")
axes[1].set_ylabel("Number of Restaurants")

plt.tight_layout()
plt.savefig("Level_3/task3_price_services.png")
plt.show()
