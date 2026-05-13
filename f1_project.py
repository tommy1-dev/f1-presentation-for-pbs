# PBS2026 Final Project
# Formula 1 Grand Prix Analysis (1950 - 2022)
# Team members: Onat Erdem, Tural Khudiyev

# import libraries
import pandas as pd
import matplotlib.pyplot as plt

# read the dataset
df = pd.read_csv("GrandPrix_races_details_1950_to_2022.csv", encoding="latin-1")

# show first 5 rows
print("First 5 rows of the dataset:")
print(df.head())

# show dataset info
print("\nDataset info:")
print(df.info())

# show statistics
print("\nStatistics:")
print(df.describe(include="all").transpose())


# check missing values
print("\nMissing values per column:")
print(df.isnull().sum())


# data cleaning thhere

# drop rows where winner is missing
df = df.dropna(subset=["Winner"])

# Laps column has null as string sometimes, fix it
df["Laps"] = pd.to_numeric(df["Laps"], errors="coerce")

# remove extra spaces in driver names
df["Winner"] = df["Winner"].str.strip()

# remove the 3-letter code at the end of driver names (like "FAN", "HAM")
# we split by space and drop the last element
df["Driver"] = df["Winner"].apply(lambda x: " ".join(x.split()[:-1]))

print("\nData after cleaning:")
print(df.head())


# analysis

# count wins per driver
top_drivers = df["Driver"].value_counts().head(10)
print("\nTop 10 drivers by wins:")
print(top_drivers)

# count wins per car and team
top_cars = df["Car"].value_counts().head(5)
print("\nTop 5 cars/teams by wins:")
print(top_cars)

# count races per year
races_per_year = df.groupby("year").size()
print("\nNumber of races per year (first 5):")
print(races_per_year.head())

# count races per country
top_countries = df["Grand Prix"].value_counts().head(10)
print("\nTop 10 countries hosting races:")
print(top_countries)


#visualizatioms

# 1)Bar chart - top 10 drivers
plt.figure(figsize=(10, 6))
plt.bar(top_drivers.index, top_drivers.values, color="red")
plt.title("Top 10 F1 Drivers by Number of Wins (1950-2022)")
plt.xlabel("Driver")
plt.ylabel("Number of Wins")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("plot1_bar_drivers.png")
plt.show()


# 2)Histogram - distribution of laps
plt.figure(figsize=(10, 6))
plt.hist(df["Laps"].dropna(), bins=20, color="blue", edgecolor="black")
plt.title("Distribution of Number of Laps per Race")
plt.xlabel("Number of Laps")
plt.ylabel("Number of Races")
plt.tight_layout()
plt.savefig("plot2_histogram_laps.png")
plt.show()


# 3)   Pie chart - top 5 teams
plt.figure(figsize=(8, 8))
plt.pie(top_cars.values, labels=top_cars.index, autopct="%1.1f%%", startangle=90)
plt.title("Top 5 Teams by Race Wins")
plt.tight_layout()
plt.savefig("plot3_pie_teams.png")
plt.show()


# 4)
# Line plot - races per year
plt.figure(figsize=(12, 6))
plt.plot(races_per_year.index, races_per_year.values, marker="o", color="green")
plt.title("Number of F1 Races per Year (1950-2022)")
plt.xlabel("Year")
plt.ylabel("Number of Races")
plt.grid(True)
plt.tight_layout()
plt.savefig("plot4_line_races.png")
plt.show()


# 5)Extra plot - top 10 countries (horizontal bar)
plt.figure(figsize=(10, 6))
plt.barh(top_countries.index[::-1], top_countries.values[::-1], color="orange")
plt.title("Top 10 Countries by Number of Grand Prix Races")
plt.xlabel("Number of Races")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("plot5_bar_countries.png")
plt.show()


# conclusion
print("\n MAIN FINDINGS")
print("1 -> The driver with the most wins is:", top_drivers.index[0], "with", top_drivers.values[0], "wins.")
print("2-> The most successful team is:", top_cars.index[0], "with", top_cars.values[0], "wins.")
print("3-> The country with the most races is:", top_countries.index[0], "with", top_countries.values[0], "races.")
print("4-> Total number of races in the dataset:", len(df))
print("5-> Total years covered:", df["year"].min(), "to", df["year"].max())
