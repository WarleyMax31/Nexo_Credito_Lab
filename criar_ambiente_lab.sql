-- =====================================================
-- PROJETO: NEXO CREDITO LAB
-- ETAPA: CRIACAO DO AMBIENTE INDEPENDENTE
-- =====================================================

-- CAMADA RAW
CREATE DATABASE IF NOT EXISTS nexo_lab_raw
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_0900_ai_ci;

-- CAMADA STAGING
CREATE DATABASE IF NOT EXISTS nexo_lab_staging
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_0900_ai_ci;

-- CAMADA CONSOLIDADA
CREATE DATABASE IF NOT EXISTS nexo_lab_credito
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_0900_ai_ci;

-- FUNCOES E PROCEDURES
CREATE DATABASE IF NOT EXISTS nexo_lab_utils
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_0900_ai_ci;

-- =====================================================
-- VALIDACAO DO AMBIENTE
-- =====================================================

SELECT
    SCHEMA_NAME AS banco_dados,
    DEFAULT_CHARACTER_SET_NAME AS charset,
    DEFAULT_COLLATION_NAME AS collation
FROM information_schema.SCHEMATA
WHERE SCHEMA_NAME IN (
    'nexo_lab_raw',
    'nexo_lab_staging',
    'nexo_lab_credito',
    'nexo_lab_utils'
)
ORDER BY SCHEMA_NAME;