import pandas as pd
import streamlit as st
from prophet import Prophet
from datetime import datetime
import plotly.graph_objects as go
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import numpy as np

def prever_consumo(df, produto):
    df_prod = df[df['Produto'] == produto][['Data', 'Consumo Diário']].dropna()
    if df_prod.empty:
        st.warning("⚠️ Dados insuficientes para previsão.")
        return

    df_prod.rename(columns={'Data': 'ds', 'Consumo Diário': 'y'}, inplace=True)
    df_prod['ds'] = pd.to_datetime(df_prod['ds'], errors='coerce')
    df_prod = df_prod.dropna()

    modelo = Prophet()
    modelo.fit(df_prod)
    futuro = modelo.make_future_dataframe(periods=30)
    previsao = modelo.predict(futuro)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df_prod['ds'], y=df_prod['y'], mode='markers', name='Histórico'))
    fig.add_trace(go.Scatter(x=previsao['ds'], y=previsao['yhat'], mode='lines', name='Previsão'))
    fig.update_layout(title=f"Previsão de Consumo para {produto}", xaxis_title="Data", yaxis_title="Consumo Diário")
    st.plotly_chart(fig, use_container_width=True)

def prever_demanda_ml(df, produto):
    df_prod = df[df['Produto'] == produto][['Data', 'Consumo Diário']].dropna()
    if df_prod.empty or len(df_prod) < 10:
        st.warning("⚠️ Dados insuficientes para previsão com ML.")
        return

    df_prod['Data'] = pd.to_datetime(df_prod['Data'], errors='coerce')
    df_prod = df_prod.dropna()
    df_prod['Dia'] = df_prod['Data'].map(pd.Timestamp.toordinal)

    X = df_prod[['Dia']]
    y = df_prod['Consumo Diário']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    modelo = LinearRegression()
    modelo.fit(X_train, y_train)

    dias_futuros = pd.date_range(df_prod['Data'].max(), periods=30)
    dias_ordinais = np.array([d.toordinal() for d in dias_futuros]).reshape(-1, 1)
    previsoes = modelo.predict(dias_ordinais)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df_prod['Data'], y=df_prod['Consumo Diário'], mode='markers', name='Histórico'))
    fig.add_trace(go.Scatter(x=dias_futuros, y=previsoes, mode='lines', name='Previsão ML'))
    fig.update_layout(title=f"Previsão de Demanda com ML para {produto}", xaxis_title="Data", yaxis_title="Consumo Diário")
    st.plotly_chart(fig, use_container_width=True)

    erro = mean_squared_error(y_test, modelo.predict(X_test)) ** 0.5
    st.caption(f"📉 Erro médio da previsão (RMSE): {erro:.2f}")

def simular_estoque(controle, produto, novo_consumo):
    try:
        dados = controle[controle['Produto'] == produto].iloc[0]
        dias = dados['Estoque Atual'] / novo_consumo
        st.metric("📆 Dias restantes simulados", f"{dias:.1f}")
    except Exception as e:
        st.error(f"Erro na simulação: {e}")

def verificar_validade(df):
    if 'Validade' not in df.columns:
        return pd.DataFrame()
    df['Validade'] = pd.to_datetime(df['Validade'], errors='coerce')
    df['Dias para Vencer'] = (df['Validade'] - pd.Timestamp.today()).dt.days
    return df[df['Dias para Vencer'] < 15]

def calcular_kpis(df):
    taxa_ruptura = (df['Abaixo do Mínimo'].sum() / len(df)) * 100 if len(df) > 0 else 0
    cobertura_media = df['Dias Restantes'].mean() if 'Dias Restantes' in df.columns else 0
    giro_estoque = df['Consumo Médio Diário'].sum() / df['Estoque Atual'].sum() if df['Estoque Atual'].sum() > 0 else 0
    excesso = df[df['Estoque Atual'] > df['Estoque Máximo']].shape[0] if 'Estoque Máximo' in df.columns else 0
    validade_critica = df[df['Dias Restantes'] < 5].shape[0] if 'Dias Restantes' in df.columns else 0
    custo_total = (df['Estoque Atual'] * df['Custo Unitário']).sum() if 'Custo Unitário' in df.columns else 0
    eficiencia = round((len(df) - df['Abaixo do Mínimo'].sum()) / len(df) * 100, 2) if len(df) > 0 else 0

    return {
        "Taxa de Ruptura (%)": round(taxa_ruptura, 1),
        "Cobertura Média (dias)": round(cobertura_media, 1),
        "Giro de Estoque": round(giro_estoque, 2),
        "Produtos com Excesso": excesso,
        "Validade Crítica (<5 dias)": validade_critica,
        "Custo Total em Estoque": round(custo_total, 2),
        "Eficiência de Compras (%)": eficiencia
    }
