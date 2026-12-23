USE GitDbPractice;
GO
-- Migration 3: add stock tracking.
IF OBJECT_ID(N'dbo.StockMovements', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.StockMovements
    (
        StockMovementId INT IDENTITY(1,1) NOT NULL
            CONSTRAINT PK_StockMovements PRIMARY KEY,
        ProductId INT NOT NULL,
        QuantityChange INT NOT NULL,
        MovementDate DATETIME2 NOT NULL
            CONSTRAINT DF_StockMovements_MovementDate DEFAULT SYSUTCDATETIME(),
        CONSTRAINT FK_StockMovements_Products
            FOREIGN KEY (ProductId) REFERENCES dbo.Products(ProductId)
    );
END;
GO
IF NOT EXISTS (SELECT 1 FROM dbo.SchemaMigrations WHERE VersionNo = 3)
    INSERT dbo.SchemaMigrations (VersionNo, MigrationName)
    VALUES (3, N'Add stock movements');
GO
