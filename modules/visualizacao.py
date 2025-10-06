import plotly.express as px
import streamlit as st

def gerar_graficos(df, controle):
    if 'Data' in df.columns:
        st.subheader("📈 Histórico de Consumo")
        fig_hist = px.line(df, x='Data', y='Consumo Diário', color='Produto',
                           title='📈 Consumo Diário ao Longo do Tempo')
        fig_hist.update_layout(
            font=dict(family="Segoe UI", size=14),
            plot_bgcolor="#F4F6F9",
            paper_bgcolor="#F4F6F9"
        )
        fig_hist.update_traces(hovertemplate='Data: %{x}<br>Consumo: %{y}<br>Produto: %{legendgroup}')
        st.plotly_chart(fig_hist, use_container_width=True)

    fig1 = px.bar(controle, x='Produto', y='Consumo Médio Diário', color='Abaixo do Mínimo',
                  color_discrete_map={True: '#E74C3C', False: '#6C63FF'},
                  title='📊 Consumo Médio Diário por Produto')
    fig1.update_layout(
        font=dict(family="Segoe UI", size=14),
        plot_bgcolor="#F4F6F9",
        paper_bgcolor="#F4F6F9"
    )
    fig1.update_traces(hovertemplate='Produto: %{x}<br>Consumo Médio: %{y}')
    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.bar(controle, x='Produto', y='Estoque Atual', color='Abaixo do Mínimo',
                  color_discrete_map={True: '#E74C3C', False: '#5145CD'},
                  title='📦 Estoque Atual por Produto')
    fig2.update_layout(
        font=dict(family="Segoe UI", size=14),
        plot_bgcolor="#F4F6F9",
        paper_bgcolor="#F4F6F9"
    )
    fig2.update_traces(hovertemplate='Produto: %{x}<br>Estoque Atual: %{y}')
    st.plotly_chart(fig2, use_container_width=True)
