import pandas as pd
import plotly.express as px
import streamlit as st

# ===== CONFIGURAÇÃO DA PÁGINA =====
st.set_page_config(
    page_title="Análise de Veículos",
    page_icon="🚗",
    layout="wide"
)

# ===== TÍTULO =====
st.title("🚗 Análise de Dados de Veículos")
st.markdown("Visualize e explore os dados de anúncios de venda de carros.")
st.divider()

# ===== LEITURA DOS DADOS =====
# Tenta carregar o arquivo CSV e exibe um erro amigável se não encontrar
try:
    car_data = pd.read_csv('vehicles.csv')
except FileNotFoundError:
    st.error("❌ Arquivo 'vehicles.csv' não encontrado. Certifique-se de que ele está na mesma pasta que o app.py.")
    st.stop()

# ===== VISÃO GERAL DOS DADOS =====
st.subheader("📊 Visão Geral dos Dados")

# Exibe métricas principais em colunas lado a lado
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total de Veículos", f"{len(car_data):,}")

with col2:
    preco_medio = car_data['price'].mean()
    st.metric("Preço Médio", f"$ {preco_medio:,.0f}")

with col3:
    km_medio = car_data['odometer'].mean()
    st.metric("Quilometragem Média", f"{km_medio:,.0f} km")

st.divider()

# ===== CHECKBOXES PARA OS GRÁFICOS =====
# Usando checkbox ao invés de button para evitar conflito entre os dois
st.subheader("📈 Gráficos")

col_hist, col_scatter = st.columns(2)

# --- Histograma ---
with col_hist:
    if st.checkbox("📊 Mostrar Histograma de Quilometragem"):
        st.write("Distribuição da quilometragem (odômetro) dos veículos anunciados.")
        fig_hist = px.histogram(
            car_data,
            x="odometer",
            title="Distribuição de Quilometragem",
            labels={"odometer": "Quilometragem (km)", "count": "Quantidade"},
            color_discrete_sequence=["#7700ff"]
        )
        fig_hist.update_layout(bargap=0.1)
        st.plotly_chart(fig_hist, use_container_width=True)

# --- Gráfico de dispersão ---
with col_scatter:
    if st.checkbox("🔵 Mostrar Gráfico de Dispersão"):
        st.write("Relação entre quilometragem e preço dos veículos.")
        fig_scatter = px.scatter(
            car_data,
            x="odometer",
            y="price",
            title="Quilometragem vs. Preço",
            labels={"odometer": "Quilometragem (km)", "price": "Preço (USD)"},
            opacity=0.5,
            color_discrete_sequence=["#00cc88"]
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

st.divider()

# ===== TABELA DE DADOS BRUTOS =====
if st.checkbox("🗃️ Mostrar tabela de dados brutos"):
    st.dataframe(car_data, use_container_width=True)

# ===== RODAPÉ =====
st.markdown("---")
st.caption("Desenvolvido por Thiago de Mattos | Dados: vehicles.csv")
