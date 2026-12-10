
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Dataset .csv")

print("\n===== COGNIFYZ DATA ANALYSIS =====")
print("TASK 2: VOTES ANALYSIS")

# Top 10 restaurants
top_votes = df.nlargest(10, "Votes")

print("\nTOP 10 RESTAURANTS BY VOTES")
print(top_votes[["Restaurant Name", "Votes", "Aggregate rating"]])

# Correlation
correlation = df["Votes"].corr(df["Aggregate rating"])
print("\nCorrelation between Votes and Ratings:", round(correlation, 3))

# Scatter plot
plt.scatter(df["Votes"], df["Aggregate rating"])
plt.title("Votes vs Restaurant Ratings")
plt.xlabel("Votes")
plt.ylabel("Aggregate Rating")
plt.tight_layout()

plt.savefig("Level_3/task2_votes_analysis.png")
plt.show()
