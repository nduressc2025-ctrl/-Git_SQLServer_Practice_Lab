USE GitDbPractice;
GO
IF OBJECT_ID(N'dbo.Products', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.Products
    (
        ProductId INT IDENTITY(1,1) NOT NULL CONSTRAINT PK_Products PRIMARY KEY,
        ProductName NVARCHAR(100) NOT NULL,
        Price DECIMAL(12,2) NOT NULL,
        CreatedAt DATETIME2 NOT NULL CONSTRAINT DF_Products_CreatedAt DEFAULT SYSUTCDATETIME()
    );
END;
GO

IF OBJECT_ID(N'dbo.SchemaMigrations', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.SchemaMigrations
    (
        VersionNo INT NOT NULL CONSTRAINT PK_SchemaMigrations PRIMARY KEY,
        MigrationName NVARCHAR(200) NOT NULL,
        AppliedAt DATETIME2 NOT NULL CONSTRAINT DF_SchemaMigrations_AppliedAt DEFAULT SYSUTCDATETIME()
    );
END;
GO

IF NOT EXISTS (SELECT 1 FROM dbo.SchemaMigrations WHERE VersionNo = 1)
    INSERT dbo.SchemaMigrations (VersionNo, MigrationName)
    VALUES (1, N'Initial products schema');
GO
