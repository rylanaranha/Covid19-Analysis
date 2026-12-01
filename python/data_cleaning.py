import pandas as pd
import os
df = pd.read_csv("data/raw/covid_data.csv")
print("Original dataset shape:", df.shape)
df = df.dropna(axis=1, how="all")
print("Shape after removing empty columns:", df.shape)
df["last_updated_date"] = pd.to_datetime(
    df["last_updated_date"],
    errors="coerce"
)
print("Duplicate records:", df.duplicated().sum())
print("Missing values:")
print(df.isnull().sum())
os.makedirs("Data/processed", exist_ok=True)
df.to_csv("Data/processed/covid_cleaned.csv", index=False)
print("\nData cleaning completed successfully!")
print("Cleaned dataset saved!")
