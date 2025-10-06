import pandas as pd
import logging

def carregar_dados(caminho):
    try:
        df = pd.read_csv(caminho, encoding='latin1', sep=';')
        df[['Consumo Diário', 'Estoque Atual', 'Estoque Mínimo', 'Estoque Máximo']] = df[
            ['Consumo Diário', 'Estoque Atual', 'Estoque Mínimo', 'Estoque Máximo']
        ].apply(pd.to_numeric, errors='coerce')
        df['Data'] = pd.to_datetime(df['Data'], errors='coerce')
        return df.dropna(subset=['Produto'])
    except Exception as e:
        logging.error(f"Erro ao carregar dados: {e}")
        return pd.DataFrame()