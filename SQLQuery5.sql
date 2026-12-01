
USE Covid19;
GO

CREATE VIEW vw_CovidAnalysis AS
SELECT
    location,
    continent,
    total_cases,
    new_cases,
    total_deaths,
    new_deaths,
    total_cases_per_million,
    total_deaths_per_million,
    total_vaccinations,
    people_vaccinated,
    people_fully_vaccinated,
    population,
    gdp_per_capita,

    ROUND(
        (total_deaths / NULLIF(total_cases, 0)) * 100,
        2
    ) AS Death_Rate,

    ROUND(
        (people_fully_vaccinated / NULLIF(population, 0)) * 100,
        2
    ) AS Vaccination_Rate

FROM dbo.CovidData
WHERE continent IS NOT NULL;
GO

