import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("API_SP.POP.TOTL_DS2_en_csv_v2_282912/API_SP.POP.TOTL_DS2_en_csv_v2_282912.csv", skiprows=4)

# Take latest population data (2024)
population = df["2024"].dropna()

# Create histogram
plt.figure(figsize=(10,6))
plt.hist(population, bins=20)

plt.title("Distribution of Population Across Countries")
plt.xlabel("Population")
plt.ylabel("Number of Countries")

plt.show()
