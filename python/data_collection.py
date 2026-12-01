import pandas as pd 
import numpy as np
import requests
import os
os.makedirs("data/raw",exist_ok=True)
url = "https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/latest/owid-covid-latest.csv"
response=requests.get(url)
response.raise_for_status()
with open("data/raw/covid_data.csv","wb") as file:
    file.write(response.content)
print("COVID-19 dataset downloaded successfully!")
df=pd.read_csv("data/raw/covid_data.csv")
print(df.head())