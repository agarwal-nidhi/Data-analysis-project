# Importing libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Creating dataframe from dataset file.

df = pd.read_csv("Zomato-data.csv")
print(df.head())

# Data Cleaning

# We will be removing "/5" part from restaurant rating for cleaner visualization purpose.

def handle_rate(rating):
    rating = str(rating).split("/")     # Converting to string
    rating = rating[0]                  # Taking only first value; leaving "/5" part
    return float(rating)                # Converting to floating value

df["rate"] = df["rate"].apply(handle_rate)
print(df.head())

# Checking for missing or null values to identify any data gaps.

print(df.isnull().sum())    # No null values in our dataset.

# Exploring Restaurant Types

# 1. Popular restaurant categories

sns.countplot(x=df["listed_in(type)"], palette="Set1", hue=df["listed_in(type)"], legend=False)
plt.title("Popular restaurant categories")
plt.xlabel("Type of restaurant")
plt.show()

# 2. Votes by Restaurant Type

restaurant_votes = df.groupby("listed_in(type)")["votes"].sum()
result = pd.DataFrame({"votes": restaurant_votes})
plt.plot(result, color="green", marker="o")
plt.title("Votes based on restaurant types")
plt.xlabel("Type of restaurant")
plt.ylabel("Votes")
plt.show()

# Identify the Most Voted Restaurant

max_votes = df["votes"].max()
most_voted_restaurant = df.loc[df["votes"] == max_votes, "name"]
print("Most voted restaurant(s):")
print(most_voted_restaurant)

# Online Order Availability

sns.countplot(x=df["online_order"], palette="Set1", hue=df["online_order"], legend=False)
plt.title("Online order availability")
plt.show()

# Checking the distribution of ratings from the rate column

df["rate"].plot.hist(bins=5)
plt.title("Ratings Distribution")
plt.show()

# Approximate Cost for Couples

sns.countplot(x=df["approx_cost(for two people)"], palette="Set1", hue=df["approx_cost(for two people)"], legend=False)
plt.title("Preferred price range for couples")
plt.show()

# Ratings Comparison - Online vs Offline Orders

plt.figure(figsize=(12, 6))
sns.boxplot(x="online_order", y="rate", data=df, palette="Set1", hue="online_order", legend=False)
plt.title("Ratings comparison")
plt.show()

# Order Mode Preferences by Restaurant Type
# Relationship between order mode (online_order) and restaurant type (listed_in(type)).

pivot_table = df.pivot_table(index="listed_in(type)", columns="online_order", aggfunc="size", fill_value=0)
sns.heatmap(pivot_table, annot=True, cmap="YlGnBu", fmt="d")
plt.title("Order Mode Preferences of Restaurant Types")
plt.xlabel("Online Order")
plt.ylabel("Restaurant Type")
plt.show()



