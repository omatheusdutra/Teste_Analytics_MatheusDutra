# ENTREGA - Teste_Analytics_MatheusDutra

## Resumo do Projeto

Este repositório contém códigos, dados simulados, análises exploratórias e visualizações geradas para o teste de Data Analytics.

Os scripts implementam: simulação de dados, limpeza, geração de CSVs, criação de um banco SQLite e geração de gráficos. Todos os arquivos necessários estão incluídos.

## Arquivos enviados

- `scripts/` — scripts Python (simulação/limpeza e EDA)

- `data/` — CSVs gerados: `data_raw.csv`, `data_clean.csv`, `summary_by_product.csv`, `top_product.csv`, `bottom_product.csv`

- `database/` — `vendas.db` (SQLite)

- `plots/` — gráficos gerados (png)

- `sql/` — `consultas_sql.sql`

- `docs/` — `relatorio_insights.md`


## Principais resultados (extraídos dos CSVs)

### Top 3 produtos por faturamento

1. **Headset** — R$ 224468.89 (Quantidade total: 88, Preço médio: R$ 2487.38)

2. **Monitor** — R$ 186248.21 (Quantidade total: 63, Preço médio: R$ 2710.16)

3. **Mouse** — R$ 147799.71 (Quantidade total: 63, Preço médio: R$ 2435.67)


### Bottom 3 produtos por faturamento

5. **Notebook** — R$ 119280.40 (Quantidade total: 68, Preço médio: R$ 1851.15)

6. **Impressora** — R$ 118659.85 (Quantidade total: 43, Preço médio: R$ 2524.23)

7. **Não Informado** — R$ 1433.82 (Quantidade total: 1, Preço médio: R$ 1433.82)


## Observações sobre os dados

- Dataset simulado com datas em 2023; foram inseridos valores nulos e duplicatas para testar robustez.

- Limpeza aplicada: remoção de duplicatas, preenchimento de `Produto` nulo com `Não Informado`, preenchimento de `Preço` com média, conversão de `Data` para datetime, `Quantidade` para inteiro e cálculo de `Total_Venda`.

- Arquivos principais de saída: `data_clean.csv`, `summary_by_product.csv`, `top_product.csv`, `bottom_product.csv`.


## Interpretação dos gráficos

### Tendência Mensal (`plots/monthly_sales.png`)

O gráfico mostra variação mensal de vendas ao longo de 2023 com picos em abril e setembro e quedas em maio e outubro, indicando sazonalidade e meses com alta demanda.

![Tendência Mensal](plots/monthly_sales.png)

### Distribuição por Categoria (`plots/category_sales_pie.png`)

A categoria 'Acessórios' representa a maior fatia das vendas, seguida por 'Periféricos' e 'Informática'.

![Distribuição por Categoria](plots/category_sales_pie.png)

### Distribuição de Preços (`plots/price_distribution_hist.png`)

O histograma revela uma ampla faixa de preços, com concentração média-alta — o que justifica estratégias diferenciadas por segmento.

![Distribuição de Preços](plots/price_distribution_hist.png)

### Quantidade por Produto (`plots/product_quantity_bar.png`)

Headset e Notebook apresentam as maiores quantidades vendidas; 'Não Informado' aparece com quantidade muito baixa (1).

![Quantidade por Produto](plots/product_quantity_bar.png)

### Top 5 Produtos (`plots/top_products_bar.png`)

Os top 5 por faturamento são visualizados no gráfico, com destaque para Headset e Monitor.

![Top 5 Produtos](plots/top_products_bar.png)


## Recomendações

1. Priorizar estoque e campanhas para os produtos top (Headset, Monitor, Mouse) para maximizar receita.

2. Investigar o item 'Não Informado' para corrigir origem dos dados e evitar perdas de receita atribuídas incorretamente.

3. Rodar ações promocionais em meses de baixa (maio e outubro) para suavizar sazonalidade.

4. Considerar bundling para produtos de baixo ticket e ajustar preços com testes A/B para melhorar margens.


## Como rodar localmente

1. Instale dependências:

```bash
pip install pandas numpy matplotlib
```

2. Gerar dados e limpeza:

```bash
python scripts/data_simulation_cleaning.py
```

3. Gerar gráficos:

```bash
python scripts/eda_plots.py
```

4. Testar queries no SQLite:

```bash
cd database
sqlite3 vendas.db
.mode column
.headers on
-- cole queries do arquivo sql/consultas_sql.sql
```


## Contato

Matheus Dutra — (adicione seu e-mail ou LinkedIn aqui)
