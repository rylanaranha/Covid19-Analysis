USE Covid19;
SELECT COUNT(*) AS Total_Records
FROM dbo.CovidData;
SELECT TOP 10 *
FROM dbo.CovidData;
SELECT TOP 10
    location,
    total_cases,
    total_deaths
FROM dbo.CovidData
WHERE continent IS NOT NULL
ORDER BY total_cases DESC;
SELECT
    continent,
    SUM(total_cases) AS Total_Cases
FROM dbo.CovidData
WHERE continent IS NOT NULL
GROUP BY continent
ORDER BY Total_Cases DESC;      
SELECT
    continent,
    SUM(total_cases) AS Total_Cases
FROM dbo.CovidData
WHERE continent IS NOT NULL
GROUP BY continent
ORDER BY Total_Cases DESC;

SELECT
    location,
    total_cases,
    total_deaths,
    ROUND(
        (total_deaths / NULLIF(total_cases, 0)) * 100,
        2
    ) AS Death_Rate_Percentage
FROM dbo.CovidData
WHERE continent IS NOT NULL
ORDER BY Death_Rate_Percentage DESC;