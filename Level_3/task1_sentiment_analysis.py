import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Dataset .csv")

# Remove missing ratings
df = df.dropna(subset=["Aggregate rating"])

# Classify sentiment
def sentiment(rating):
    if rating >= 4:
        return "Positive"
    elif rating >= 2.5:
        return "Neutral"
    else:
        return "Negative"

df["Sentiment"] = df["Aggregate rating"].apply(sentiment)

print("\n===== COGNIFYZ DATA ANALYSIS =====")
print("TASK 1: SENTIMENT ANALYSIS")

print("\nSentiment Distribution:")
print(df["Sentiment"].value_counts())

# Create chart
df["Sentiment"].value_counts().plot(
    kind="bar",
    title="Restaurant Sentiment Analysis",
    xlabel="Sentiment",
    ylabel="Number of Restaurants"
)

plt.tight_layout()
plt.savefig("Level_3/task1_sentiment_analysis.png")
plt.show()