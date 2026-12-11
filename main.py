import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/sales.csv')

# Converter a coluna de data
df['data'] = pd.to_datetime(df['data'])

# Padronizar o status
df['status'] = df['status'].str.strip().str.lower()

# Remover pedidos duplicados
df = df.drop_duplicates(subset='pedido_id')

# Criar coluna de receita
df['receita'] = df['quantidade'] * df['preco_unitario']

# Salvar a base limpa
df.to_csv(
    'data/sales_clean.csv',
    sep=';',
    decimal=',',
    index=False
)

# Ler novamente a base limpa
df = pd.read_csv(
    'data/sales_clean.csv',
    sep=';',
    decimal=',',
    parse_dates=['data']
)


# Filtrar os dados por categoria, quando necessário
def filtrar_categoria(df, categoria=None):
    if categoria is not None:
        return df[df['categoria'] == categoria]

    return df


# Calcular a receita total dos pedidos concluídos
def calcular_receita(df, categoria=None):
    dados = filtrar_categoria(df, categoria)
    concluidos = dados[dados['status'] == 'concluido']

    return concluidos['receita'].sum()


# Contar os pedidos concluídos
def contar_pedidos(df, categoria=None):
    dados = filtrar_categoria(df, categoria)
    concluidos = dados[dados['status'] == 'concluido']

    return concluidos['pedido_id'].nunique()


# Calcular o ticket médio
def calcular_ticket_medio(df, categoria=None):
    receita = calcular_receita(df, categoria)
    pedidos = contar_pedidos(df, categoria)

    if pedidos == 0:
        return 0

    return receita / pedidos


# Contar clientes únicos com pedidos concluídos
def contar_clientes(df, categoria=None):
    dados = filtrar_categoria(df, categoria)
    concluidos = dados[dados['status'] == 'concluido']

    return concluidos['cliente_id'].nunique()


# Calcular a taxa de cancelamento
def calcular_taxa_cancelamento(df, categoria=None):
    dados = filtrar_categoria(df, categoria)

    total_pedidos = dados['pedido_id'].nunique()
    cancelados = dados[dados['status'] == 'cancelado']['pedido_id'].nunique()

    if total_pedidos == 0:
        return 0

    return (cancelados / total_pedidos) * 100


# Calcular receita mensal
def calcular_receita_mensal(df, categoria=None):
    dados = filtrar_categoria(df, categoria)

    concluidos = dados[dados['status'] == 'concluido'].copy()

    concluidos['mes'] = concluidos['data'].dt.to_period('M').astype(str)

    receita_mensal = (
        concluidos.groupby('mes')['receita']
        .sum()
        .reset_index()
    )

    return receita_mensal


# Testar as métricas
print("Receita total:", calcular_receita(df))
print("Pedidos concluídos:", contar_pedidos(df))
print("Ticket médio:", calcular_ticket_medio(df))
print("Clientes únicos:", contar_clientes(df))
print("Taxa de cancelamento:", calcular_taxa_cancelamento(df))
print("\nReceita por mês:")
print(calcular_receita_mensal(df))


# Conferir o resultado
print(df.head())
print(df.shape)
print(df.dtypes)
