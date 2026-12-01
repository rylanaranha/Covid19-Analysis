import pandas as pd
df = pd.read_csv("Data/processed/covid_cleaned.csv")
selected_columns = [
    "iso_code",
    "continent",
    "location",
    "last_updated_date",
    "total_cases",
    "new_cases",
    "total_deaths",
    "new_deaths",
    "total_cases_per_million",
    "total_deaths_per_million",
    "total_vaccinations",
    "people_vaccinated",
    "people_fully_vaccinated",
    "population",
    "gdp_per_capita"
]
df_selected = df[selected_columns]
print("Selected dataset shape:", df_selected.shape)
print("\nSelected columns:")
print(df_selected.columns.tolist())
df_selected.to_csv(
    "Data/processed/covid_selected.csv",
    index=False
)
print("\nFeature selection completed!")
