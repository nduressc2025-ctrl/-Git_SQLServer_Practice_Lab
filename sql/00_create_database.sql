-- Run this script in SSMS while connected to your local/dev SQL Server.
IF DB_ID(N'GitDbPractice') IS NULL
    CREATE DATABASE GitDbPractice;
GO
