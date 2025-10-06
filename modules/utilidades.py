from datetime import datetime

def registrar_decisao(produto, acao, obs):
    with open("historico/historico_decisoes.csv", "a") as f:
        f.write(f"{datetime.now()};{produto};{acao};{obs}\n")