import pandas as pd

def sugerir_promocoes(controle):
    sugestoes = []

    for _, row in controle.iterrows():
        produto = row.get('Produto')
        estoque_atual = row.get('Estoque Atual', 0)
        estoque_maximo = row.get('Estoque Máximo', 0)
        dias_validade = row.get('Dias Restantes', 30)
        giro = row.get('Consumo Médio Diário', 1)

        # Contagem de critérios
        criterios = 0
        if dias_validade < 15:
            criterios += 1
        if giro < 0.5:
            criterios += 1
        if estoque_atual > estoque_maximo:
            criterios += 1

        # Aplicar desconto com base nos critérios
        if criterios > 0:
            if criterios == 1:
                desconto = 10
            elif criterios == 2:
                desconto = 20
            else:
                desconto = 30

            sugestoes.append({
                "Produto": produto,
                "Estoque Atual": estoque_atual,
                "Estoque Máximo": estoque_maximo,
                "Dias Restantes": dias_validade,
                "Giro": round(giro, 2),
                "Desconto Sugerido (%)": desconto
            })

    return pd.DataFrame(sugestoes)

