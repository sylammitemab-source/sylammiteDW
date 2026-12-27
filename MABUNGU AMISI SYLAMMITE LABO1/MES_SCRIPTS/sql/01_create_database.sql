-- Création de l'entrepôt et contrôle de son état
IF DB_ID('UPL_DWH') IS NULL
    CREATE DATABASE UPL_DWH;
GO
SELECT name, state_desc FROM sys.databases WHERE name = 'UPL_DWH';
GO
