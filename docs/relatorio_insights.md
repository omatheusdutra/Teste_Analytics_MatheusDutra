# Relatório de Insights

**Resumo:**  
Analisamos um dataset simulado de vendas para 2023 com 80 registros limpos. O produto com maior faturamento foi **Notebook** (categoria: Informática), com total de vendas de R$ 11.870,00.

**Principais insights e recomendações:**
1. **Concentração de receita**: Um pequeno conjunto de produtos concentra grande parte do faturamento. Recomenda-se priorizar estoque e campanhas para esses itens, como notebooks e monitores.

2. **Sazonalidade mensal**: Observa-se variação ao longo do ano, com produtos menos vendidos em junho de 2024. Recomenda-se alinhar promoções a meses de pico e estimular demanda em períodos fracos.

3. **Baixa performance**: Produtos no bottom 10% de vendas devem ser analisados (preço, promoção, disponibilidade). Ações sugeridas: bundling, testes de preço ou promoções específicas para aumentar a rotatividade.

**Observação técnica:** Foram aplicados preenchimentos por média (preço), quantidade mínima = 1 e remoção de duplicatas. Para decisões finais, recomenda-se incorporar margens, custos e sazonalidade real de mercado.