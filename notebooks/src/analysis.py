import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("../cleaned_road_accidents.csv")

# Display records
print(df.head())

# Calculate KPIs
print("Total Accidents:", len(df))
print("Total Casualties:", df["Number_of_Casualties"].sum())

# Severity analysis
print(df["Accident_Severity"].value_counts())

# Location analysis
df["Local_Authority_(District)"].value_counts().head(10).plot(
    kind="bar", title="Accidents by Location"
)
plt.show()

# Severity pie chart
df["Accident_Severity"].value_counts().plot(
    kind="pie", autopct="%1.1f%%"
)
plt.show()

print("Analysis Completed Successfully!")
