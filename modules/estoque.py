import pandas as pd
from datetime import datetime, timedelta

def calcular_controle(df):
    consumo = df.groupby('Produto')['Consumo Diário'].mean().reset_index(name='Consumo Médio Diário')
    estoque = df.groupby('Produto')[['Estoque Atual', 'Estoque Mínimo', 'Estoque Máximo']].last().reset_index()
    controle = consumo.merge(estoque, on='Produto')
    controle['Dias Restantes'] = (controle['Estoque Atual'] / controle['Consumo Médio Diário']).replace([float('inf'), -float('inf')], 0).fillna(0)
    controle['Abaixo do Mínimo'] = controle['Estoque Atual'] < controle['Estoque Mínimo']
    controle['Sugestão de Compra'] = (controle['Estoque Máximo'] - controle['Estoque Atual']).clip(lower=0)
    controle['Data de Compra Ideal'] = controle['Dias Restantes'].apply(lambda x: 'Hoje' if x <= 0 else (datetime.today() + timedelta(days=int(x))).strftime('%d/%m/%Y'))
    controle['Data Prevista de Falta'] = controle['Dias Restantes'].apply(lambda x: 'Já acabou' if x <= 0 else (datetime.today() + timedelta(days=int(x))).strftime('%d/%m/%Y'))
    return controle
