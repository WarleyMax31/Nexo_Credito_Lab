
# =====================================================
# PROJETO: NEXO CREDITO LAB
# OBJETIVO: VALIDAR OS DADOS EXPORTADOS
# =====================================================

from pathlib import Path
import pandas as pd


PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_DADOS = PASTA_PROJETO / "dados_limpos"

TOTAL_ESPERADO = 35428
TABELAS_ESPERADAS = 17


arquivos = sorted(PASTA_DADOS.glob("*.csv"))

resultados = []
falhas = []


print("=" * 75)
print("VALIDACAO DOS DADOS LIMPOS")
print("=" * 75)


for arquivo in arquivos:

    try:

        df = pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype="string"
        )

        resultados.append({
            "tabela": arquivo.stem,
            "registros": len(df),
            "colunas": len(df.columns),
            "valores_nulos": int(df.isna().sum().sum()),
            "duplicidades": int(df.duplicated().sum())
        })

    except Exception as erro:

        falhas.append(arquivo.name)
        print(f"[ERRO] {arquivo.name}: {erro}")


df_validacao = pd.DataFrame(
    resultados,
    columns=[
        "tabela",
        "registros",
        "colunas",
        "valores_nulos",
        "duplicidades"
    ]
)

print(df_validacao.to_string(index=False))


total_registros = df_validacao["registros"].sum()

print("=" * 75)
print(f"Tabelas encontradas: {len(arquivos)}")
print(f"Tabelas validadas: {len(resultados)}")
print(f"Total de registros: {total_registros}")
print(f"Falhas de leitura: {len(falhas)}")

if (
    len(arquivos) == TABELAS_ESPERADAS
    and len(resultados) == TABELAS_ESPERADAS
    and total_registros == TOTAL_ESPERADO
    and not falhas
):

    print("VALIDACAO QUANTITATIVA CONCLUIDA COM SUCESSO!")

else:

    print("ATENCAO: FORAM IDENTIFICADAS DIVERGENCIAS.")

print("=" * 75)
