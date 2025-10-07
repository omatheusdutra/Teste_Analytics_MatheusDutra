"""
Análise exploratória de dados (EDA) do dataset limpo.
Gera vários gráficos na pasta 'plots' com confirmação antes de sobrescrever arquivos existentes.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

# ------------------- Função para salvar plot com confirmação -------------------
def save_plot_with_confirmation(fig, path):
    if os.path.exists(path):
        resp = input(f"O arquivo '{path}' já existe. Deseja sobrescrever? (s/n): ").strip().lower()
        if resp != "s":
            print(f"Plot '{path}' não foi sobrescrito.")
            plt.close(fig)
            return
    fig.savefig(path)
    print(f"Plot salvo em: {path}")
    plt.close(fig)

# ------------------- Diretórios base -------------------
# BASE_DIR aponta para a raiz do projeto, independente de onde o script for executado
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
PLOTS_DIR = os.path.join(BASE_DIR, "plots")

os.makedirs(PLOTS_DIR, exist_ok=True)

CLEAN_CSV = os.path.join(DATA_DIR, "data_clean.csv")

# ------------------- Carregar dataset limpo -------------------
df = pd.read_csv(CLEAN_CSV, parse_dates=["Data"])
df["Mês"] = df["Data"].dt.to_period("M")

# ------------------- Gráfico 1: Tendência Mensal de Vendas -------------------
monthly_sales = df.groupby("Mês")["Total_Venda"].sum()
fig1 = plt.figure(figsize=(10, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Tendência Mensal de Vendas (2023)")
plt.xlabel("Mês")
plt.ylabel("Total de Vendas (R$)")
plt.grid(True)
plt.tight_layout()
save_plot_with_confirmation(fig1, os.path.join(PLOTS_DIR, "monthly_sales.png"))

# ------------------- Gráfico 2: Top 5 Produtos Mais Vendidos -------------------
top_products = df.groupby("Produto")["Total_Venda"].sum().sort_values(ascending=False).head(5)
fig2 = plt.figure(figsize=(8, 5))
top_products.plot(kind="bar", color="skyblue")
plt.title("Top 5 Produtos Mais Vendidos")
plt.xlabel("Produto")
plt.ylabel("Total de Vendas (R$)")
plt.xticks(rotation=45)
plt.tight_layout()
save_plot_with_confirmation(fig2, os.path.join(PLOTS_DIR, "top_products_bar.png"))

# ------------------- Gráfico 3: Vendas por Categoria -------------------
category_sales = df.groupby("Categoria")["Total_Venda"].sum()
fig3 = plt.figure(figsize=(6, 6))
category_sales.plot(kind="pie", autopct="%1.1f%%", startangle=140, shadow=True)
plt.title("Distribuição de Vendas por Categoria")
plt.ylabel("")
plt.tight_layout()
save_plot_with_confirmation(fig3, os.path.join(PLOTS_DIR, "category_sales_pie.png"))

# ------------------- Gráfico 4: Quantidade Vendida por Produto -------------------
product_quantity = df.groupby("Produto")["Quantidade"].sum().sort_values(ascending=False)
fig4 = plt.figure(figsize=(8, 5))
product_quantity.plot(kind="bar", color="orange")
plt.title("Quantidade Total Vendida por Produto")
plt.xlabel("Produto")
plt.ylabel("Quantidade")
plt.xticks(rotation=45)
plt.tight_layout()
save_plot_with_confirmation(fig4, os.path.join(PLOTS_DIR, "product_quantity_bar.png"))

# ------------------- Gráfico 5: Distribuição de Preço -------------------
fig5 = plt.figure(figsize=(8, 5))
df["Preço"].plot(kind="hist", bins=15, color="green", edgecolor="black")
plt.title("Distribuição de Preço dos Produtos")
plt.xlabel("Preço (R$)")
plt.ylabel("Frequência")
plt.tight_layout()
save_plot_with_confirmation(fig5, os.path.join(PLOTS_DIR, "price_distribution_hist.png"))

print("\nTodos os gráficos foram processados na pasta:", PLOTS_DIR)
