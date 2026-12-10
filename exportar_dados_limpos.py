
# =====================================================
# PROJETO: NEXO CREDITO LAB
# OBJETIVO: EXPORTAR OS DADOS JA TRATADOS
# =====================================================

from pathlib import Path

import pandas as pd
import mysql.connector


# =====================================================
# 1. CONFIGURACOES
# =====================================================

PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_SAIDA = PASTA_PROJETO / "dados_limpos"

PASTA_SAIDA.mkdir(exist_ok=True)

BANCO_ORIGEM = "nexo_staging"


# =====================================================
# 2. TABELAS PARA EXPORTACAO
# =====================================================

TABELAS = [
    "analises_credito",
    "antecipacao_recebiveis",
    "antecipacoes",
    "clientes_contatos",
    "contratos",
    "despesas_operacionais",
    "empresas",
    "garantias",
    "historico_status",
    "metas_mensais",
    "operacoes_credito",
    "pagamentos",
    "parcelas",
    "recebiveis",
    "receitas_financeiras",
    "renegociacoes",
    "sacados"
]


# =====================================================
# 3. FUNCAO DE EXPORTACAO
# =====================================================

def exportar_dados():

    conexao = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="",
        database=BANCO_ORIGEM,
        charset="utf8mb4",
        autocommit=False
    )

    cursor = conexao.cursor()

    total_registros = 0
    tabelas_exportadas = 0
    falhas = []

    try:

        # Protecao contra alteracoes no banco original
        conexao.start_transaction(
            readonly=True,
            consistent_snapshot=True,
            isolation_level="REPEATABLE READ"
        )

        print("=" * 65)
        print("EXPORTACAO - NEXO CREDITO LAB")
        print(f"Banco de origem: {BANCO_ORIGEM}")
        print("=" * 65)

        for tabela in TABELAS:

            try:

                consulta = (
                    f"SELECT * FROM "
                    f"`{BANCO_ORIGEM}`.`{tabela}`"
                )

                cursor.execute(consulta)

                registros = cursor.fetchall()
                colunas = cursor.column_names

                df = pd.DataFrame(
                    registros,
                    columns=colunas
                )

                arquivo = PASTA_SAIDA / f"{tabela}.csv"

                df.to_csv(
                    arquivo,
                    index=False,
                    sep=";",
                    encoding="utf-8-sig"
                )

                quantidade = len(df)

                total_registros += quantidade
                tabelas_exportadas += 1

                print(
                    f"[OK] {tabela:<25} "
                    f"{quantidade:>6} registros"
                )

            except Exception as erro:

                falhas.append(tabela)
                print(f"[ERRO] {tabela}: {erro}")

    finally:

        conexao.rollback()
        cursor.close()
        conexao.close()

    print("=" * 65)
    print(f"Tabelas exportadas: {tabelas_exportadas}/{len(TABELAS)}")
    print(f"Total de registros: {total_registros}")
    print(f"Falhas: {len(falhas)}")
    print(f"Destino: {PASTA_SAIDA}")

    if falhas:
        print(f"Tabelas com falha: {falhas}")
    else:
        print("EXPORTACAO CONCLUIDA COM SUCESSO!")

    print("=" * 65)


# =====================================================
# 4. EXECUCAO
# =====================================================

if __name__ == "__main__":

    exportar_dados()
