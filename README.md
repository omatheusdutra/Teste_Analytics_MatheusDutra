# 🛍️ Projeto Data Analytics

Transforme dados em insights estratégicos! 💡 Este projeto combina simulação de vendas, limpeza de dados, análise exploratória e visualizações impactantes para gerar informações acionáveis sobre produtos e tendências do mercado.

Ambiente usado: VSCode


## 🚀 Funcionalidades

### 1️⃣ Simulação e Limpeza de Dados
- Criação de dataset de vendas com 80 registros simulados (≥50).  
- Introdução de ruído: valores nulos e duplicados para testar robustez.  
- Geração de arquivos:
  - [data_clean.csv](data/data_clean.csv) → dataset limpo  
  - [summary_by_product.csv](data/summary_by_product.csv) → resumo de vendas por produto
  - [vendas.db](database/vendas.db) → banco SQLite com a tabela vendas

---

### 2️⃣ Análise Exploratória e Visualização
- Gráficos estratégicos:
- [monthly_sales.png](plots/monthly_sales.png) → tendência mensal de vendas 📈  
- [top_products_bar.png](plots/top_products_bar.png) → Top produtos mais vendidos 🏆  
- [category_sales_pie.png](plots/category_sales_pie.png) → distribuição de vendas por categoria 📊  
- [product_quantity_bar.png](plots/product_quantity_bar.png) → quantidade vendida por produto 📦  
- [price_distribution_hist.png](plots/price_distribution_hist.png) → distribuição de preços dos produtos 💰  

Confirmação antes de sobrescrever arquivos existentes ✅  

Permite identificar padrões, sazonalidades e oportunidades de negócio 🔍  

---

### 3️⃣ SQL e Relatórios
- Consultas SQL detalhadas em [consultas_sql.sql](sql/consultas_sql.sql) 📝  
  - Inclui query que retorna produtos vendidos em um mês específico ou uma mensagem caso não haja resultados 📅  
- Relatório de insights atualizado em [relatorio_insights.md](docs/relatorio_insights.md) 📄, incluindo:  
  - Top 3 produtos por faturamento 🥇  
  - Bottom 3 produtos por faturamento 🥉  
  - Principais recomendações estratégicas baseadas nos dados 💡  
- Banco SQLite [vendas.db](database/vendas.db) permite testar queries diretamente 💾


##  📁 Estrutura do Projeto
```
Teste_Analytics_MatheusDutra/
│
├─ scripts/
│   ├─ data_simulation_cleaning.py  # Simulação + limpeza de dados
│   ├─ eda_plots.py                 # Geração de gráficos
│  
├─ data/
│   ├─ data_raw.csv                  # Dataset original
│   ├─ data_clean.csv                # Dataset limpo
│   ├─ summary_by_product.csv        # Resumo de vendas
│   ├─ top_product.csv               # Produto mais vendido
│   └─ bottom_product.csv            # Produto menos vendido
│
├─ database/
│   └─ vendas.db                     # banco SQLite com tabela vendas
│
├─ plots/
│   ├─ monthly_sales.png             # Tendência mensal
│   ├─ top_products_bar.png          # Top 5 produtos
│   ├─ category_sales_pie.png        # Distribuição por categoria
│   ├─ product_quantity_bar.png      # Quantidade vendida
│   └─ price_distribution_hist.png   # Distribuição de preços
│
├─ sql/
│   └─ consultas_sql.sql             # Consultas SQL explicadas
│
├─ docs/
│   └─ relatorio_insights.md         # Insights do projeto com top/bottom produtos
│
├─ README.md
└─ .gitignore

```


## ⚡ Como Executar

### 1️⃣ Instalar Dependências
```
pip install pandas numpy matplotlib
```

## 2️⃣ Gerar Dados e Limpeza

```
python scripts/data_simulation_cleaning.py
```
Gera datasets limpos e resumo por produto automaticamente.

## 3️⃣ Gerar Gráficos
```
python scripts/eda_plots.py

```
Cria gráficos de tendência mensal e Top 5 produtos na pasta plots/.

## 🔗 Ligação entre Scripts, CSVs e SQL

O projeto utiliza uma **abordagem híbrida**: Python para geração e visualização de dados, e SQL para consultas analíticas.  

### 1️⃣ Scripts Python
- **`data_simulation_cleaning.py`**  
  - Simula um **dataset de vendas** com 80 registros e faz a **limpeza de dados**.  
  - Gera os arquivos CSV:
    - `data_clean.csv` → dados limpos.
    - `summary_by_product.csv` → resumo de vendas por produto.
- **`eda_plots.py`**  
  - Lê o **dataset limpo (`data_clean.csv`)** e gera **gráficos exploratórios** (`monthly_sales.png` e `top_products_bar.png`).  
  - Permite **visualizar insights de forma gráfica**, semelhante ao que uma query SQL faria.

### 2️⃣ Queries SQL
- Arquivo **`consultas_sql.sql`** contém **consultas analíticas** que podem ser executadas em um banco de dados relacional.  
- Serve para mostrar como os mesmos insights obtidos via Python poderiam ser consultados **diretamente em SQL**.  

### 3️⃣ Ligação entre Python e SQL
- **CSV como ponte:**  
  - Os arquivos gerados pelos scripts Python podem ser **importados em qualquer banco de dados**.  
  - As queries do `consultas_sql.sql` podem então ser executadas **sobre esses dados**, gerando resultados equivalentes aos cálculos e resumos feitos pelo Python.
- **Exemplo prático:**  
  - O gráfico de Top 5 produtos (`top_products_bar.png`) é baseado no **total de vendas por produto**, que também pode ser obtido com uma query SQL `SUM(Total_Venda) GROUP BY Produto`.

> Dessa forma, o projeto mostra **duas formas complementares de análise de dados**: via Python (visual e automatizado) e via SQL (relacional e consultável).


## 💻 Testando as Queries SQL no SQLite

No PowerShell:
```
cd Teste_Analytics_MatheusDutra
sqlite3 vendas.db
```
Dentro do SQLite, copie e cole as queries do arquivo [consultas_sql.sql](sql/consultas_sql.sql).


## 📊 Conferindo Resultados

- **Dados:** explore [data_clean.csv](data/data_clean.csv) e [summary_by_product.csv](data/summary_by_product.csv)  
- **Gráficos:** visualize [monthly_sales.png](plots/monthly_sales.png) e [top_products_bar.png](plots/top_products_bar.png)  
- **SQL & Relatório:** confira análises detalhadas em [consultas_sql.sql](sql/consultas_sql.sql) e [relatorio_insights.md](docs/relatorio_insights.md)

---

## 🎯 Diferenciais do Projeto

- Estrutura **modular e profissional**, pronta para expansão  
- Scripts **auto-suficientes** e fáceis de executar  
- Geração rápida de **insights estratégicos**  
- Ideal para **apresentações gerenciais e decisões baseadas em dados**  
- Perfeito para **portfólio ou apresentação a clientes e recrutadores**


## ⚠️ Observações e Suposições

- O dataset simulado contém dados de 01/01/2023 a 31/12/2023.

- A instrução SQL pedia análise de junho de 2024; usamos junho de 2023 e documentamos a suposição.

- Valores nulos e duplicados foram adicionados intencionalmente e tratados para garantir consistência.

- Os insights identificados nos gráficos e relatórios são baseados em dados simulados, portanto servem como exemplo de análise exploratória.