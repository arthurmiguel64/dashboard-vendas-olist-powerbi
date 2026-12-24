# Dashboard de Vendas — Mercado Livre

Dashboard executivo desenvolvido no **Power BI** com base no dataset público do mercado livre na, focado em análise de receita (GMV sem frete), volume de pedidos, ticket médio e desempenho por categoria.

img/dashboard_preview.png

## 🎯 Objetivo do Projeto
Apoiar a tomada de decisão comercial respondendo a três perguntas principais:
- Qual é o faturamento, volume de pedidos e ticket médio de produtos entregues?
- Como as vendas evoluem ao longo do tempo (tendência e sazonalidade)?
- Quais categorias concentram a maior parte da receita?

## 🛠️ Ferramentas e Etapas
- **Python (Pandas):** limpeza, filtro de pedidos entregues e consolidação da `base_bi.csv` em granularidade de item.
- **Power BI:** modelagem de dados, criação da tabela `_Medidas` e desenvolvimento do visual executivo.
- **DAX:**
  - `Receita = SUM(base_bi[price])`
  - `Frete = SUM(base_bi[freight_value])`
  - `Pedidos = DISTINCTCOUNT(base_bi[order_id])`
  - `Ticket Médio = DIVIDE([Receita], [Pedidos], 0)`

## 💡 Principais Insights
- Pico de vendas em novembro de 2017: O mês de maior faturamento foi 2017-11 (R$ 987.765,37), superando o patamar regular de 2018 (como 2018-05 com R$ 977.544,69 e 2018-04 com R$ 973.534,09), o que reforça a sazonalidade da Black Friday.

- Concentração no Top 10 de categorias: As 10 principais categorias concentram 62,43% da receita total (R$ 8.254.334,23 de R$ 13.221.498,11), com liderança de health_beauty (R$ 1,23 Mi), watches_gifts (R$ 1,17 Mi) e bed_bath_table (R$ 1,02 Mi).

- Peso do frete no valor final: O frete totaliza R$ 2.198.275,64, o que equivale a 16,63% sobre a receita de produtos (price) e a 14,26% do valor total pago (produtos + frete).

## 📂 Como visualizar
1. Baixe o arquivo `dashboard_olist.pbix`.
2. Abra no **Power BI Desktop**.


<img width="635" height="338" alt="Captura de tela 2026-12-21 111850" src="https://github.com/user-attachments/assets/71cb4b63-5531-436e-a2a6-71e376599334" />

