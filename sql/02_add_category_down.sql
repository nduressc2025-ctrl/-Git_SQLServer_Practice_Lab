USE GitDbPractice;
GO
-- Roll back migration 2. This drops Category and any values stored in it.
IF COL_LENGTH(N'dbo.Products', N'Category') IS NOT NULL
    ALTER TABLE dbo.Products DROP COLUMN Category;
GO
DELETE FROM dbo.SchemaMigrations WHERE VersionNo = 2;
GO
