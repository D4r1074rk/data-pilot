
import pandas as pd

# Carregar os dados tratados
df = pd.read_csv(
    "data/sales_clean.csv",
    sep=";",
    decimal=",",
    parse_dates=["data"]
)


def calcular_receita():
    concluidos = df[df["status"] == "concluido"]
    return float(concluidos["receita"].sum())


def contar_pedidos():
    concluidos = df[df["status"] == "concluido"]
    return int(concluidos["pedido_id"].nunique())


def calcular_ticket_medio():
    receita = calcular_receita()
    pedidos = contar_pedidos()

    if pedidos == 0:
        return 0.0

    return float(receita / pedidos)


def contar_clientes():
    concluidos = df[df["status"] == "concluido"]
    return int(concluidos["cliente_id"].nunique())


def calcular_taxa_cancelamento():
    total = df["pedido_id"].nunique()
    cancelados = df[df["status"] == "cancelado"]["pedido_id"].nunique()

    if total == 0:
        return 0.0

    return float((cancelados / total) * 100)



def categoria_maior_faturamento():
    concluidos = df[df["status"] == "concluido"]

    receita_categoria = (
        concluidos.groupby("categoria")["receita"]
        .sum()
        .sort_values(ascending=False)
    )

    if receita_categoria.empty:
        return {"mensagem": "Não existem vendas concluídas."}

    categoria = receita_categoria.index[0]
    receita = receita_categoria.iloc[0]

    return {
        "categoria": categoria,
        "faturamento": float(receita)
    }
