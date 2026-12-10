SELECT
    TABLE_SCHEMA AS banco,
    TABLE_NAME AS tabela,
    TABLE_TYPE AS tipo,
    TABLE_ROWS AS registros_estimados
FROM information_schema.TABLES
WHERE TABLE_SCHEMA IN (
    'nexo_staging',
    'nexo_credito_original'
)
AND TABLE_TYPE = 'BASE TABLE'
ORDER BY
    TABLE_SCHEMA,
    TABLE_NAME;