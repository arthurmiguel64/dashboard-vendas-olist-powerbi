import pandas as pd

# 1. Carregar arquivos
pedidos = pd.read_csv("data/raw/olist_orders_dataset.csv")
itens = pd.read_csv("data/raw/olist_order_items_dataset.csv")
produtos = pd.read_csv("data/raw/olist_products_dataset.csv")
traducao = pd.read_csv(
    "data/raw/product_category_name_translation.csv"
)

# 2. Converter data
pedidos["order_purchase_timestamp"] = pd.to_datetime(
    pedidos["order_purchase_timestamp"]
)

# 3. Criar calendário diário a partir das datas de compra
datas_pedido = pedidos["order_purchase_timestamp"].dropna()
if datas_pedido.empty:
    raise ValueError("Não há datas válidas em order_purchase_timestamp.")

calendario = pd.DataFrame(
    {
        "data": pd.date_range(
            start=datas_pedido.min().normalize(),
            end=datas_pedido.max().normalize(),
            freq="D"
        )
    }
)
calendario["ano"] = calendario["data"].dt.year
calendario["mes_num"] = calendario["data"].dt.month
nomes_meses = [
    "janeiro", "fevereiro", "marco", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"
]
calendario["mes"] = calendario["mes_num"].map(
    dict(enumerate(nomes_meses, start=1))
)
calendario["ano_mes"] = calendario["data"].dt.to_period("M").astype(str)
calendario.to_csv(
    "data/calendario.csv",
    index=False,
    encoding="utf-8-sig"
)

# 4. Considerar somente pedidos entregues
pedidos_entregues = pedidos[
    pedidos["order_status"] == "delivered"
]

# 5. Cruzar vendas com pedidos
vendas = itens.merge(
    pedidos_entregues[
        ["order_id", "order_purchase_timestamp"]
    ],
    on="order_id",
    how="inner"
)

# 6. Cruzar com produtos
vendas = vendas.merge(
    produtos[
        ["product_id", "product_category_name"]
    ],
    on="product_id",
    how="left"
)

# 7. Cruzar com tradução
vendas = vendas.merge(
    traducao,
    on="product_category_name",
    how="left"
)

# 8. Padronizar categorias
vendas["categoria"] = (
    vendas["product_category_name_english"]
    .fillna(vendas["product_category_name"])
    .fillna("nao_informado")
)

# 9. Criar coluna de mês
vendas["mes"] = (
    vendas["order_purchase_timestamp"]
    .dt.to_period("M")
    .astype(str)
)

# 10. Selecionar colunas necessárias
base_bi = vendas[
    [
        "order_id",
        "order_item_id",
        "product_id",
        "seller_id",
        "order_purchase_timestamp",
        "mes",
        "categoria",
        "price",
        "freight_value"
    ]
].copy()

# 11. Exportar para o Power BI
base_bi.to_csv(
    "data/base_bi.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Base preparada com sucesso!")
print("Dimensões:", base_bi.shape)
print(base_bi.head())