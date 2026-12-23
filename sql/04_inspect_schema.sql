USE GitDbPractice;
GO
-- Applied migrations
SELECT VersionNo, MigrationName, AppliedAt
FROM dbo.SchemaMigrations
ORDER BY VersionNo;

-- Current tables and columns
SELECT
    s.name AS SchemaName,
    t.name AS TableName,
    c.column_id AS ColumnOrder,
    c.name AS ColumnName,
    TYPE_NAME(c.user_type_id) AS DataType,
    c.max_length,
    c.is_nullable
FROM sys.tables AS t
JOIN sys.schemas AS s ON s.schema_id = t.schema_id
JOIN sys.columns AS c ON c.object_id = t.object_id
WHERE s.name = N'dbo'
ORDER BY t.name, c.column_id;
GO
