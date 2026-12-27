-- Le mot de passe vient de la variable d'environnement UPL_ETL_PASSWORD,
-- lue par sqlcmd : il n'est jamais écrit dans ce fichier.
IF SUSER_ID('upl_etl') IS NULL
    CREATE LOGIN upl_etl WITH PASSWORD = '$(UPL_ETL_PASSWORD)', DEFAULT_DATABASE = UPL_DWH;
GO
USE UPL_DWH;
GO
IF USER_ID('upl_etl') IS NULL
    CREATE USER upl_etl FOR LOGIN upl_etl;
GO
ALTER ROLE db_datareader ADD MEMBER upl_etl;  -- lecture
ALTER ROLE db_datawriter ADD MEMBER upl_etl;  -- écriture
ALTER ROLE db_ddladmin   ADD MEMBER upl_etl;  -- création des tables
GO
SELECT u.name AS utilisateur, r.name AS role_attribue
FROM sys.database_role_members m
JOIN sys.database_principals r ON r.principal_id = m.role_principal_id
JOIN sys.database_principals u ON u.principal_id = m.member_principal_id
WHERE u.name = 'upl_etl';
GO
