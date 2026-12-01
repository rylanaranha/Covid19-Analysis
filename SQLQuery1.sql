use Covid19;
CREATE TABLE CovidData (
    iso_code VARCHAR(20),
    continent VARCHAR(50),
    location VARCHAR(100),
    last_updated_date DATE,
    total_cases FLOAT,
    new_cases FLOAT,
    total_deaths FLOAT,
    new_deaths FLOAT,
    total_cases_per_million FLOAT,
    total_deaths_per_million FLOAT,
    total_vaccinations FLOAT,
    people_vaccinated FLOAT,
    people_fully_vaccinated FLOAT,
    population FLOAT,
    gdp_per_capita FLOAT
);