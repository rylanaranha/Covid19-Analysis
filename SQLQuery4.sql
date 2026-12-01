SELECT TOP 10
    location,
    population,
    people_fully_vaccinated,
    ROUND(
        (people_fully_vaccinated / NULLIF(population, 0)) * 100,
        2
    ) AS Vaccination_Percentage
FROM dbo.CovidData
WHERE continent IS NOT NULL
AND people_fully_vaccinated IS NOT NULL
AND population IS NOT NULL
ORDER BY Vaccination_Percentage DESC;

SELECT
    SUM(total_cases) AS Total_Cases,
    SUM(total_deaths) AS Total_Deaths,
    SUM(people_fully_vaccinated) AS Fully_Vaccinated,
    SUM(population) AS Total_Population
FROM dbo.CovidData
WHERE continent IS NOT NULL;