import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/rainfall in india 1901-2015.csv")

print(df.head())
print(df.shape)
print(df.isnull().sum())

# Annual Rainfall Trend

annual = df.groupby("YEAR")["ANNUAL"].mean()

plt.figure(figsize=(12,6))
plt.plot(annual)
plt.title("India Annual Rainfall Trend")
plt.xlabel("Year")
plt.ylabel("Rainfall")
plt.grid()

plt.savefig("outputs/rainfall_trend.png")
plt.show()