# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
# Load Dataset
restaurants = pd.read_excel(r"C:\Users\prath\OneDrive\Desktop\Restaurant Analytics Project\Dataset\data.xlsx")

country = pd.read_excel(r"C:\Users\prath\OneDrive\Desktop\Restaurant Analytics Project\Dataset\Country-Code.xlsx")

# Preview Dataset
print(restaurants.head())
print(country.head())

# Understand Dataset

print("Dataset Shape:")
print(restaurants.shape)
print("\nColumn Names:")
print(restaurants.columns)
print("\nDataset Information:")
restaurants.info()
print("\nSummary Statistics:")
print(restaurants.describe())
print("\nMissing Values:")
print(restaurants.isnull().sum())
print("\nDuplicate Rows:")
print(restaurants.duplicated().sum())
print("\nDuplicate Restaurant IDs:")
print(restaurants["Restaurant ID"].duplicated().sum())

# Data Cleaning

clean_df = restaurants.copy()
print(clean_df.isnull().sum())
clean_df["Restaurant Name"] = clean_df["Restaurant Name"].fillna("Unknown")
clean_df["Cuisines"] = clean_df["Cuisines"].fillna("Unknown")
print(clean_df.isnull().sum())

# Merge Country Names

clean_df = clean_df.merge(
    country,
    on="Country Code",
    how="left"
)
print(clean_df.head())

# Save Clean Dataset

clean_df.to_csv(
    r"C:\Users\prath\OneDrive\Desktop\Restaurant Analytics Project\Dataset\clean_restaurants.csv",
    index=False
)

print("Clean dataset saved successfully!")

#Geographical Distribution

print("\nRestaurants by City:\n")

city_count = clean_df["City"].value_counts()

print(city_count)
print("\nTop 10 Cities")

print(city_count.head(10))
print("\nCity with Maximum Restaurants")

print(city_count.idxmax())

print(city_count.max())
print("\nCities with Minimum Restaurants")
minimum = city_count.min()
print(city_count[city_count == minimum])

top10 = city_count.head(10)

plt.figure(figsize=(12,6))

plt.bar(top10.index, top10.values)

plt.title("Top 10 Cities by Number of Restaurants")

plt.xlabel("City")

plt.ylabel("Number of Restaurants")

plt.xticks(rotation=45)

plt.tight_layout()

# Business Insight:
# Most restaurants are concentrated in a few major cities.
# Many smaller cities have only one restaurant,
# indicating potential expansion opportunities.

#  Franchise Presence

print("\n===== Franchise Presence =====")

franchise = clean_df["Restaurant Name"].value_counts()

print(franchise.head(20))
top10_franchise = franchise.head(10)

print(top10_franchise)

# ---------- Graph ----------

plt.figure(figsize=(12,6))

plt.bar(top10_franchise.index,
        top10_franchise.values)

plt.title("Top 10 Restaurant Franchises")

plt.xlabel("Restaurant Name")

plt.ylabel("Number of Outlets")

plt.xticks(rotation=45)

plt.tight_layout()

# Business Insight:
# Cafe Coffee Day has the highest number of restaurant outlets,
# followed by Domino's Pizza and Subway, indicating
# these brands have the strongest market presence.

# Table Booking Analysis

print("\n===== Table Booking =====")

table_booking = clean_df["Has Table booking"].value_counts()

print(table_booking)

#  Online Delivery Analysis
print("\n===== Online Delivery =====")

online_delivery = clean_df["Has Online delivery"].value_counts()

print(online_delivery)

# Percentage

online_delivery_percentage = (
    clean_df["Has Online delivery"]
    .value_counts(normalize=True)
    * 100
)

print("\n===== Online Delivery Percentage =====")

print(online_delivery_percentage)

# ---------- Pie Chart ----------

plt.figure(figsize=(7,7))

plt.pie(
    online_delivery,
    labels=online_delivery.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Restaurants Providing Online Delivery")

plt.savefig(
    r"C:\Users\prath\OneDrive\Desktop\Restaurant Analytics Project\Images\Online_Delivery.png",
    dpi=300
)

# Business Insight
# The majority of restaurants do not provide online delivery,
# while a smaller percentage offer delivery services.

#  Votes Comparison



print("\n===== Votes Comparison =====")

votes = clean_df.groupby("Has Online delivery")["Votes"].sum()

print(votes)

difference = abs(votes["Yes"] - votes["No"])

print("\nDifference in Votes:")

print(difference)

# ---------- Bar Chart ----------

plt.figure(figsize=(6,5))

plt.bar(
    votes.index,
    votes.values
)

plt.title("Votes by Online Delivery")

plt.xlabel("Online Delivery")

plt.ylabel("Total Votes")

plt.savefig(
    r"C:\Users\prath\OneDrive\Desktop\Restaurant Analytics Project\Images\Votes_Comparison.png",
    dpi=300
)

# Business Insight
# Restaurants offering online delivery receive significantly
# more customer engagement in terms of votes.

clean_df.groupby("Has Online delivery")["Votes"].sum()

#  Top 10 Cuisines
print("\n===== Top 10 Cuisines =====")

# Split cuisines and count each cuisine separately
cuisines = (
    clean_df["Cuisines"]
    .str.split(", ")
    .explode()
)

top10_cuisines = cuisines.value_counts().head(10)

print(top10_cuisines)

plt.figure(figsize=(12,6))

plt.bar(
    top10_cuisines.index,
    top10_cuisines.values
)

plt.title("Top 10 Most Served Cuisines")

plt.xlabel("Cuisine")

plt.ylabel("Number of Restaurants")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    r"C:\Users\prath\OneDrive\Desktop\Restaurant Analytics Project\Images\Top_10_Cuisines.png",
    dpi=300
)
# Business Insight
# North Indian, Chinese and Fast Food cuisines dominate
# the restaurant market, indicating strong customer demand.


# Q7 - Cost Distribution
 

print("\n===== Cost Distribution =====")

print(clean_df["Average Cost for two"].describe())

# ---------- Histogram ----------

plt.figure(figsize=(10,6))

plt.hist(
    clean_df["Average Cost for two"],
    bins=30
)

plt.title("Distribution of Average Cost for Two")

plt.xlabel("Average Cost for Two")

plt.ylabel("Number of Restaurants")

plt.tight_layout()

plt.savefig(
    r"C:\Users\prath\OneDrive\Desktop\Restaurant Analytics Project\Images\Cost_Distribution.png",
    dpi=300
)
# Business Insight
# Most restaurants fall within the lower and medium
# price ranges, while only a few are premium restaurants.

# Q8 - Rating Distribution

print("\n===== Rating Distribution =====")

print(clean_df["Aggregate rating"].describe())

# ---------- Histogram ----------

plt.figure(figsize=(10,6))

plt.hist(
    clean_df["Aggregate rating"],
    bins=20
)

plt.title("Distribution of Restaurant Ratings")

plt.xlabel("Aggregate Rating")

plt.ylabel("Number of Restaurants")

plt.tight_layout()

plt.savefig(
    r"C:\Users\prath\OneDrive\Desktop\Restaurant Analytics Project\Images\Rating_Distribution.png",
    dpi=300
)


# Business Insight
# Most restaurants have ratings between 3 and 4.5,
# indicating generally positive customer satisfaction.


# Q9 - Factors Affecting Ratings


print("\n===== Average Rating by Table Booking =====")

table_rating = clean_df.groupby("Has Table booking")["Aggregate rating"].mean()

print(table_rating)

plt.figure(figsize=(6,5))

plt.bar(
    table_rating.index,
    table_rating.values
)

plt.title("Average Rating by Table Booking")

plt.xlabel("Table Booking")

plt.ylabel("Average Rating")

plt.tight_layout()

plt.savefig(
    r"C:\Users\prath\OneDrive\Desktop\Restaurant Analytics Project\Images\TableBooking_vs_Rating.png",
    dpi=300
)

#Average rating by online delivery
print("\n===== Average Rating by Online Delivery =====")

delivery_rating = clean_df.groupby("Has Online delivery")["Aggregate rating"].mean()

print(delivery_rating)

plt.figure(figsize=(6,5))

plt.bar(
    delivery_rating.index,
    delivery_rating.values
)

plt.title("Average Rating by Online Delivery")

plt.xlabel("Online Delivery")

plt.ylabel("Average Rating")

plt.tight_layout()

plt.savefig(
    r"C:\Users\prath\OneDrive\Desktop\Restaurant Analytics Project\Images\OnlineDelivery_vs_Rating.png",
    dpi=300
)

#Average rating by price range

print("\n===== Average Rating by Price Range =====")

price_rating = clean_df.groupby("Price range")["Aggregate rating"].mean()

print(price_rating)

plt.figure(figsize=(8,5))

plt.bar(
    price_rating.index.astype(str),
    price_rating.values
)

plt.title("Average Rating by Price Range")

plt.xlabel("Price Range")

plt.ylabel("Average Rating")

plt.tight_layout()

plt.savefig(
    r"C:\Users\prath\OneDrive\Desktop\Restaurant Analytics Project\Images\PriceRange_vs_Rating.png",
    dpi=300
)


# Business Insight
# Table booking, online delivery, and price range all show
# relationships with restaurant ratings. These factors can help
# identify high-performing restaurants.