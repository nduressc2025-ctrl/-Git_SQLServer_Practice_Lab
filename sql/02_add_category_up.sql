USE GitDbPractice;
GO
-- Migration 2: add a Category column.
IF COL_LENGTH(N'dbo.Products', N'Category') IS NULL
    ALTER TABLE dbo.Products ADD Category NVARCHAR(60) NULL;
GO
IF NOT EXISTS (SELECT 1 FROM dbo.SchemaMigrations WHERE VersionNo = 2)
    INSERT dbo.SchemaMigrations (VersionNo, MigrationName)
    VALUES (2, N'Add product category');
GO
