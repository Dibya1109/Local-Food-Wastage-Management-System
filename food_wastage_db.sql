CREATE DATABASE food_wastage_db;
USE food_wastage_db;

CREATE TABLE providers (
    Provider_ID INT PRIMARY KEY,
    Name VARCHAR(255),
    Type VARCHAR(100),
    Address TEXT,
    City VARCHAR(100),
    Contact VARCHAR(100)
);

CREATE TABLE receivers (
    Receiver_ID INT PRIMARY KEY,
    Name VARCHAR(255),
    Type VARCHAR(100),
    City VARCHAR(100),
    Contact VARCHAR(100)
);

CREATE TABLE food_listings (
    Food_ID INT PRIMARY KEY,
    Food_Name VARCHAR(100),
    Quantity INT,
    Expiry_Date DATE,
    Provider_ID INT,
    Provider_Type VARCHAR(100),
    Location VARCHAR(100),
    Food_Type VARCHAR(50),
    Meal_Type VARCHAR(50),
    FOREIGN KEY (Provider_ID) REFERENCES providers(Provider_ID)
);

CREATE TABLE claims (
    Claim_ID INT PRIMARY KEY,
    Food_ID INT,
    Receiver_ID INT,
    Status VARCHAR(50),
    Timestamp DATETIME,
    FOREIGN KEY (Food_ID) REFERENCES food_listings(Food_ID),
    FOREIGN KEY (Receiver_ID) REFERENCES receivers(Receiver_ID)
);

SHOW TABLES;

USE food_wastage_db;

SELECT COUNT(*) AS providers_count FROM providers;
SELECT COUNT(*) AS receivers_count FROM receivers;
SELECT COUNT(*) AS food_listings_count FROM food_listings;
SELECT COUNT(*) AS claims_count FROM claims;

SELECT 
    p.City,
    COUNT(DISTINCT p.Provider_ID) AS Total_Providers,
    COUNT(DISTINCT r.Receiver_ID) AS Total_Receivers
FROM providers p
LEFT JOIN receivers r ON p.City = r.City
GROUP BY p.City
ORDER BY Total_Providers DESC;

SELECT 
    p.Type,
    COUNT(p.Provider_ID) AS Total_Providers,
    SUM(fl.Quantity) AS Total_Food_Contributed
FROM providers p
JOIN food_listings fl ON p.Provider_ID = fl.Provider_ID
GROUP BY p.Type
ORDER BY Total_Food_Contributed DESC;

SELECT 
    Name,
    Type,
    Address,
    City,
    Contact
FROM providers
WHERE City = 'New Jessica'
ORDER BY Name;

SELECT 
    r.Name,
    r.Type,
    r.City,
    COUNT(c.Claim_ID) AS Total_Claims
FROM receivers r
JOIN claims c ON r.Receiver_ID = c.Receiver_ID
GROUP BY r.Receiver_ID, r.Name, r.Type, r.City
ORDER BY Total_Claims DESC
LIMIT 10;

SELECT 
    SUM(Quantity) AS Total_Food_Available,
    COUNT(Food_ID) AS Total_Listings
FROM food_listings;

SELECT 
    Location AS City,
    COUNT(Food_ID) AS Total_Listings,
    SUM(Quantity) AS Total_Quantity
FROM food_listings
GROUP BY Location
ORDER BY Total_Listings DESC
LIMIT 10;

SELECT 
    Food_Type,
    COUNT(Food_ID) AS Total_Listings,
    SUM(Quantity) AS Total_Quantity
FROM food_listings
GROUP BY Food_Type
ORDER BY Total_Listings DESC;

SELECT 
    fl.Food_Name,
    fl.Food_Type,
    COUNT(c.Claim_ID) AS Total_Claims
FROM food_listings fl
JOIN claims c ON fl.Food_ID = c.Food_ID
GROUP BY fl.Food_ID, fl.Food_Name, fl.Food_Type
ORDER BY Total_Claims DESC
LIMIT 10;

SELECT 
    p.Name,
    p.Type,
    p.City,
    COUNT(c.Claim_ID) AS Successful_Claims
FROM providers p
JOIN food_listings fl ON p.Provider_ID = fl.Provider_ID
JOIN claims c ON fl.Food_ID = c.Food_ID
WHERE c.Status = 'Completed'
GROUP BY p.Provider_ID, p.Name, p.Type, p.City
ORDER BY Successful_Claims DESC
LIMIT 10;

SELECT 
    Status,
    COUNT(Claim_ID) AS Total_Claims,
    ROUND(COUNT(Claim_ID) * 100.0 / (SELECT COUNT(*) FROM claims), 2) AS Percentage
FROM claims
GROUP BY Status
ORDER BY Total_Claims DESC;

SELECT 
    ROUND(AVG(fl.Quantity), 2) AS Avg_Quantity_Per_Receiver
FROM claims c
JOIN food_listings fl ON c.Food_ID = fl.Food_ID;

SELECT 
    fl.Meal_Type,
    COUNT(c.Claim_ID) AS Total_Claims
FROM food_listings fl
JOIN claims c ON fl.Food_ID = c.Food_ID
GROUP BY fl.Meal_Type
ORDER BY Total_Claims DESC;

SELECT 
    p.Name,
    p.Type,
    p.City,
    SUM(fl.Quantity) AS Total_Quantity_Donated
FROM providers p
JOIN food_listings fl ON p.Provider_ID = fl.Provider_ID
GROUP BY p.Provider_ID, p.Name, p.Type, p.City
ORDER BY Total_Quantity_Donated DESC
LIMIT 10;

SELECT 
    fl.Food_Name,
    fl.Food_Type,
    fl.Meal_Type,
    fl.Expiry_Date,
    COUNT(c.Claim_ID) AS Total_Claims
FROM food_listings fl
JOIN claims c ON fl.Food_ID = c.Food_ID
GROUP BY fl.Food_ID, fl.Food_Name, fl.Food_Type, fl.Meal_Type, fl.Expiry_Date
ORDER BY Total_Claims DESC
LIMIT 10;

SELECT 
    p.City,
    COUNT(c.Claim_ID) AS Successful_Claims
FROM providers p
JOIN food_listings fl ON p.Provider_ID = fl.Provider_ID
JOIN claims c ON fl.Food_ID = c.Food_ID
WHERE c.Status = 'Completed'
GROUP BY p.City
ORDER BY Successful_Claims DESC
LIMIT 10;

SELECT Expiry_Date FROM food_listings LIMIT 5;
DELETE FROM claims;
DELETE FROM food_listings;
SET SQL_SAFE_UPDATES = 0;
DELETE FROM claims;
DELETE FROM food_listings;
SET SQL_SAFE_UPDATES = 1;

SET SQL_SAFE_UPDATES = 0;
DELETE FROM claims;
DELETE FROM food_listings;
SET SQL_SAFE_UPDATES = 1;