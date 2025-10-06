import pdfplumber
import datetime

def extrair_dados_pdf(pdf_file):
    """
    Extrai dados de produtos de uma nota fiscal em PDF.
    Retorna uma lista de dicionários com os campos exigidos para o controle de estoque.
    """
    dados = []
    try:
        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                table = page.extract_table()
                if table:
                    for row in table[1:]:  # Ignora cabeçalho
                        if len(row) >= 3:
                            produto = row[0]
                            quantidade = row[1]
                            preco_unitario = row[2]
                            try:
                                quantidade = int(quantidade)
                                preco_unitario = float(preco_unitario.replace(",", "."))
                            except:
                                continue
                            dados.append({
                                "Data": datetime.date.today().strftime("%d/%m/%Y"),
                                "Produto": produto,
                                "Categoria": "Importado",
                                "Estoque Atual": quantidade,
                                "Estoque Mínimo": 0,
                                "Estoque Máximo": 0,
                                "Consumo Diário": 0,
                                "Preço Unitário": preco_unitario,
                                "Data Ultima Compra": datetime.date.today().strftime("%d/%m/%Y"),
                                "Validade": "",
                                "Fornecedor": "Nota Fiscal",
                                "Estoque Restante": quantidade
                            })
    except Exception as e:
        print(f"Erro ao processar o PDF: {e}")
    return dados