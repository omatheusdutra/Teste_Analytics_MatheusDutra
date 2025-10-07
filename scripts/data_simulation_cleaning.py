"""
Script de simulação, limpeza e análise de vendas.
Gera relatório completo em CSVs dentro da pasta 'data'.
Antes de sobrescrever qualquer arquivo, pede confirmação ao usuário.
"""

import pandas as pd
import numpy as np
import os

# ------------------- Função para salvar CSV com confirmação -------------------
def save_csv_with_confirmation(df, path):
    if os.path.exists(path):
        resp = input(f"O arquivo '{path}' já existe. Deseja sobrescrever? (s/n): ").strip().lower()
        if resp != "s":
            print(f"Arquivo '{path}' não foi sobrescrito.")
            return
    df.to_csv(path, index=False)
    print(f"Arquivo salvo em: {path}")

# ------------------- Função principal -------------------
def generate_sales_report(num_records=80, start_date="2023-01-01", end_date="2023-12-31"):
    # Caminho base do projeto (pasta)
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # Diretório data dentro da raiz do projeto
    DATA_DIR = os.path.join(BASE_DIR, "data")
    os.makedirs(DATA_DIR, exist_ok=True)

    # Arquivos de saída
    paths = {
        name: os.path.join(DATA_DIR, f"{name}.csv")
        for name in ["data_raw", "data_clean", "summary_by_product", "top_product", "bottom_product"]
    }

    # ------------------- Simulação de dados -------------------
    np.random.seed(42)
    df = pd.DataFrame({
        "ID": range(1, num_records + 1),
        "Data": np.random.choice(pd.date_range(start_date, end_date), num_records),
        "Produto": np.random.choice(["Notebook", "Mouse", "Teclado", "Monitor", "Headset", "Impressora"], num_records),
        "Categoria": np.random.choice(["Informática", "Acessórios", "Periféricos"], num_records),
        "Quantidade": np.random.randint(1, 10, num_records),
        "Preço": np.round(np.random.uniform(50, 5000, num_records), 2)
    })

    # Introduzir nulos e duplicatas
    df.loc[5, "Produto"] = None
    df.loc[10, "Preço"] = None
    df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

    # Salvar dataset bruto
    save_csv_with_confirmation(df, paths["data_raw"])

    # ------------------- Limpeza -------------------
    df_clean = (
        df.drop_duplicates()
          .copy()
          .assign(
              Produto=lambda x: x["Produto"].fillna("Não Informado"),
              Preço=lambda x: x["Preço"].fillna(x["Preço"].mean()),
              Data=lambda x: pd.to_datetime(x["Data"]),
              Quantidade=lambda x: x["Quantidade"].astype(int),
              Total_Venda=lambda x: x["Quantidade"] * x["Preço"]
          )
    )
    save_csv_with_confirmation(df_clean, paths["data_clean"])

    # ------------------- Resumo por produto -------------------
    summary = (
        df_clean.groupby("Produto", as_index=False)
                .agg(Total_Venda=("Total_Venda", "sum"),
                     Quantidade_Total=("Quantidade", "sum"),
                     Preço_Médio=("Preço", "mean"))
                .sort_values("Total_Venda", ascending=False)
    )
    save_csv_with_confirmation(summary, paths["summary_by_product"])

    # Produto mais vendido
    top_produto = summary.iloc[[0]]
    save_csv_with_confirmation(top_produto, paths["top_product"])

    # Produto menos vendido
    bottom_produto = summary.iloc[[-1]]
    save_csv_with_confirmation(bottom_produto, paths["bottom_product"])

    return paths

# ------------------- Execução -------------------
if __name__ == "__main__":
    files = generate_sales_report()
    print("\nArquivos gerados (ou não sobrescritos):")
    for name, path in files.items():
        print(f"{name}: {path}")
