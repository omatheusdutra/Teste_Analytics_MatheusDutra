-- Consulta 1: listar produto, categoria e soma total de vendas (Quantidade * Preço) por produto,
-- ordenado pelo valor total de vendas em ordem decrescente.

SELECT 
    Produto,
    Categoria,
    SUM(Quantidade * Preço) AS Total_Vendas
FROM vendas
GROUP BY Produto, Categoria
ORDER BY Total_Vendas DESC;

-- Consulta 2: identificar os produtos que venderam menos no mês de junho de 2024.
-- Nota: o dataset deste projeto cobre 2023 apenas; a consulta é genérica e funcionará se houver dados em 2024.

-- Produtos vendidos em junho de 2024 ou mensagem caso não haja vendas
SELECT Produto, Total_Vendas_Junho
FROM (
    SELECT 
        Produto,
        SUM(Quantidade * Preço) AS Total_Vendas_Junho
    FROM vendas
    WHERE strftime('%Y-%m', Data) = '2024-06'
    GROUP BY Produto
    ORDER BY Total_Vendas_Junho ASC
)
UNION ALL
SELECT 'Nenhum produto vendido em junho de 2024', NULL
WHERE NOT EXISTS (
    SELECT 1
    FROM vendas
    WHERE strftime('%Y-%m', Data) = '2024-06'
);


