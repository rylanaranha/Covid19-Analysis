import pandas as pd
import pyodbc
df = pd.read_csv("Data/processed/covid_selected.csv")
print("Dataset loaded:", df.shape)
df["last_updated_date"] = pd.to_datetime(
    df["last_updated_date"],
    errors="coerce"
).dt.date
df = df.astype(object).where(pd.notna(df), None)
server = r"LAPTOP-P70JL9VO\SQLEXPRESS"
database = "Covid19"
driver = "{ODBC Driver 17 for SQL Server}"
connection_string = (
    f"DRIVER={driver};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
)
connection = pyodbc.connect(connection_string)
cursor = connection.cursor()
insert_query = """
INSERT INTO dbo.CovidData (
    iso_code, continent, location, last_updated_date,
    total_cases, new_cases, total_deaths, new_deaths,
    total_cases_per_million, total_deaths_per_million,
    total_vaccinations, people_vaccinated,
    people_fully_vaccinated, population, gdp_per_capita
)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
"""
rows = list(df.itertuples(index=False, name=None))
cursor.executemany(insert_query, rows)
connection.commit()
print("Data inserted successfully!")
print("Total records inserted:", len(rows))
cursor.close()
connection.close()
