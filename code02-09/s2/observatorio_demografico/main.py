import pandas as pd
from pyodide.http import open_url  # pyright: ignore[reportMissingImports]
import io

print("--- Iniciando o Script Python ---")

try:
    # Busca a pasta data/ de forma relativa ao servidor local
    conteudo_csv = open_url("data/populacao_municipios_2022.csv")

    df = pd.read_csv(io.StringIO(conteudo_csv.read()))
    print("Dataset carregado com sucesso no arquivo main.py!")
    print(f"Total de municípios mapeados: {len(df)}")

    total_coletado = df["POP. COLETADA"].sum()
    total_imputado = df["POP. IMPUTADA"].sum()
    total_geral = df["POP. TOTAL"].sum()

    print("\n--- Resultados Consolidados do Censo 2022 ---")
    print(f"Soma da População Coletada: {total_coletado:,}")
    print(f"Soma da População Imputada: {total_imputado:,}")
    print(f"População Total do Brasil: {total_geral:,}")

    print("\n--- Visualização das Primeiras Linhas (Head) ---")
    print(df.head())

except Exception as e:
    print(f"Erro ao carregar ao arquivo no main.py: {e}")
