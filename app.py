
import streamlit as st
import pandas as pd
import plotly.express as px
import chat

# Configuração da página
st.set_page_config(
    page_title="Data Pilot",
    page_icon="📊",
    layout="wide"
)

# Carregamento dos dados tratados
df = pd.read_csv(
    "data/sales_clean.csv",
    sep=";",
    decimal=",",
    parse_dates=["data"]
)

# Título do dashboard
st.title("📊 Data Pilot - Dashboard de Vendas")
st.write("Visualize os principais indicadores de desempenho das vendas.")

# Filtro por categoria
st.subheader("Filtros")

categorias = ["Todas"] + sorted(df["categoria"].dropna().unique().tolist())

categoria_selecionada = st.selectbox(
    "Selecione uma categoria:",
    categorias
)

# Aplicar filtro
if categoria_selecionada != "Todas":
    df = df[df["categoria"] == categoria_selecionada]


# Considerar apenas pedidos concluídos nos indicadores de vendas
concluidos = df[df["status"] == "concluido"]

# Calcular os indicadores
receita_total = concluidos["receita"].sum()
total_pedidos = concluidos["pedido_id"].nunique()
ticket_medio = receita_total / total_pedidos if total_pedidos > 0 else 0
total_clientes = concluidos["cliente_id"].nunique()

# Calcular taxa de cancelamento
total_geral = df["pedido_id"].nunique()
total_cancelados = df[df["status"] == "cancelado"]["pedido_id"].nunique()
taxa_cancelamento = (
    total_cancelados / total_geral * 100 if total_geral > 0 else 0
)

# Exibir indicadores no dashboard
st.subheader("Indicadores Gerais")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Receita Total", f"R$ {receita_total:,.2f}")
col2.metric("Pedidos Concluídos", total_pedidos)
col3.metric("Ticket Médio", f"R$ {ticket_medio:,.2f}")
col4.metric("Clientes", total_clientes)
col5.metric("Taxa de Cancelamento", f"{taxa_cancelamento:.1f}%")



# Agrupar a receita por mês
concluidos = concluidos.copy()
concluidos["mes"] = concluidos["data"].dt.to_period("M").astype(str)

receita_mensal = (
    concluidos.groupby("mes")["receita"]
    .sum()
    .reset_index()
)

# Criar gráfico de faturamento mensal
st.subheader("Faturamento Mensal")

fig = px.bar(
    receita_mensal,
    x="mes",
    y="receita",
    title="Receita por Mês",
    labels={
        "mes": "Mês",
        "receita": "Receita (R$)"
    },
    text_auto=".2s"
)

fig.update_layout(
    xaxis_title="Mês",
    yaxis_title="Receita (R$)",
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)



# Chat com inteligência artificial
st.divider()
st.subheader("🤖 Assistente Inteligente - Data Pilot")

st.write(
    "Faça perguntas sobre os dados de vendas e receba "
    "respostas baseadas nos indicadores reais."
)

# Inicializar histórico da conversa
if "historico" not in st.session_state:
    st.session_state.historico = []

# Exibir mensagens anteriores
for mensagem in st.session_state.historico:
    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])

# Campo para digitar perguntas
pergunta = st.chat_input("Pergunte algo sobre as vendas...")

if pergunta:
    # Exibir pergunta do usuário
    st.session_state.historico.append({
        "role": "user",
        "content": pergunta
    })

    with st.chat_message("user"):
        st.markdown(pergunta)

    # Consultar a inteligência artificial
    with st.chat_message("assistant"):
        with st.spinner("Analisando os dados..."):
            try:
                resposta = chat.responder(pergunta)
                st.markdown(resposta)

                st.session_state.historico.append({
                    "role": "assistant",
                    "content": resposta
                })

            except Exception as erro:
                st.error(f"Erro ao consultar a IA: {erro}")

