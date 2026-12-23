USE GitDbPractice;
GO
-- Roll back migration 3. Stock movement records will be deleted.
IF OBJECT_ID(N'dbo.StockMovements', N'U') IS NOT NULL
    DROP TABLE dbo.StockMovements;
GO
DELETE FROM dbo.SchemaMigrations WHERE VersionNo = 3;
GO
