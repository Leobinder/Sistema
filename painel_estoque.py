import streamlit as st
import pandas as pd
import io
import os
from modules.estoque import calcular_controle
from modules.limpeza import carregar_dados
from modules.analise import (
    prever_consumo,
    prever_demanda_ml,
    simular_estoque,
    verificar_validade,
    calcular_kpis
)
from modules.visualizacao import gerar_graficos
from modules.email import enviar_email
from modules.utilidades import registrar_decisao
from modules.visual import aplicar_estilo
from modules.extrator_pdf import extrair_dados_pdf
from modules.sugestao_promocoes import sugerir_promocoes


def exportar_relatorio(df, controle):
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        controle.to_excel(writer, index=False, sheet_name='Relatório')
        df.to_excel(writer, index=False, sheet_name='Histórico')
    st.download_button("Baixar relatório Excel", data=output.getvalue(), file_name="relatorio_estoque.xlsx")
    return output

def enviar_relatorio_por_email(output):
    destinatario = st.text_input("E-mail do destinatário")
    if st.button("Enviar"):
        if "@" not in destinatario or "." not in destinatario:
            st.error("E-mail inválido.")
            return
        with open("reports/relatorio_estoque.xlsx", "wb") as f:
            f.write(output.getvalue())
        enviar_email(destinatario)
        st.success("Relatório enviado com sucesso.")

def registrar_decisao_usuario(controle):
    produto_hist = st.selectbox("Produto para registrar", controle['Produto'].unique())
    acao = st.selectbox("Ação", ["Compra realizada", "Ajuste de estoque", "Promoção aplicada"])
    observacao = st.text_input("Observação")
    if st.button("Registrar decisão"):
        registrar_decisao(produto_hist, acao, observacao)
        st.success("Decisão registrada com sucesso.")

def painel_estoque():
    st.set_page_config(page_title="Painel de Estoque", layout="wide")
    aplicar_estilo()

    with st.sidebar:
        logo_path = "assets/logo_empresa.png"
    if os.path.exists(logo_path):
        st.image(logo_path, width=180)
    else:
        st.markdown("## Sistema de Estoque")
        st.caption("Logo não encontrado: exibindo título alternativo.")

    # ✅ Navegação funcional
    pagina = st.radio("Navegação", [
        "Visão Geral", "Previsões", "Compras", "Validade", "Relatórios", "Previsão ML"
    ])

    # ✅ Rodapé estilizado (mantido)
    st.markdown("""
        <div class="rodape-sidebar">
            <p>Sistema de Controle de Estoque v1.0</p>
            <p>© 2025 Sua Empresa. Todos os direitos reservados.</p>
        </div>
    """, unsafe_allow_html=True)

    df = carregar_dados("data/estoque_com_historico.csv")
    if df.empty:
        st.warning("Nenhum dado disponível para análise.")
        return

    controle = calcular_controle(df)
    produtos = controle['Produto'].unique()
    selecionados = st.multiselect("Filtrar produtos", produtos, default=list(produtos))
    df = df[df['Produto'].isin(selecionados)]
    controle = controle[controle['Produto'].isin(selecionados)]

    st.subheader("📥 Adicionar Produtos via Nota Fiscal")
    uploaded_pdf = st.file_uploader("Arraste e solte a nota fiscal em PDF", type=["pdf"])
    if uploaded_pdf:
        st.info("Processando nota fiscal...")
        novos_produtos = extrair_dados_pdf(uploaded_pdf)
        if novos_produtos:
            df_novos = pd.DataFrame(novos_produtos)
            st.success("Produtos extraídos com sucesso:")
            st.dataframe(df_novos)
            if st.button("✅ Adicionar à base de dados"):
                csv_path = "data/estoque_com_historico.csv"
                if os.path.exists(csv_path):
                    df_base = pd.read_csv(csv_path, encoding="utf-8", sep=";")
                    df_final = pd.concat([df_base, df_novos], ignore_index=True)
                else:
                    df_final = df_novos
                df_final.to_csv(csv_path, index=False, encoding="utf-8", sep=";")
                st.success("Produtos adicionados à base de dados com sucesso!")
        else:
            st.warning("Nenhuma tabela de produtos encontrada no PDF.")

    st.subheader("📤 Exportar Notas Fiscais")
    PASTA_PDF = "pdf_file"
    os.makedirs(PASTA_PDF, exist_ok=True)
    uploaded_pdfs = st.file_uploader(
        "Arraste e solte os arquivos PDF de notas fiscais aqui",
        type=["pdf"],
        accept_multiple_files=True
    )
    if uploaded_pdfs:
        for pdf in uploaded_pdfs:
            caminho_arquivo = os.path.join(PASTA_PDF, pdf.name)
            with open(caminho_arquivo, "wb") as f:
                f.write(pdf.getbuffer())
        st.success(f"{len(uploaded_pdfs)} nota(s) fiscal(is) exportada(s) com sucesso para a pasta '{PASTA_PDF}'.")

    if pagina == "Visão Geral":
        st.subheader("Relatório de Estoque")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""<div class="card"><div class="metric-title">Total de Produtos</div><div class="metric-value">{len(controle)}</div></div>""", unsafe_allow_html=True)
        with col2:
            st.markdown(f"""<div class="card"><div class="metric-title">Abaixo do Mínimo</div><div class="metric-value">{controle['Abaixo do Mínimo'].sum()}</div></div>""", unsafe_allow_html=True)
        with col3:
            st.markdown(f"""<div class="card"><div class="metric-title">Estoque Médio</div><div class="metric-value">{round(controle['Estoque Atual'].mean(), 2)}</div></div>""", unsafe_allow_html=True)

        st.dataframe(controle)
        st.divider()
        gerar_graficos(df, controle)

        st.subheader("Indicadores de Performance")
        kpis = calcular_kpis(controle)
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""<div class="card"><div class="metric-title">Taxa de Ruptura</div><div class="metric-value">{kpis['Taxa de Ruptura (%)']}%</div></div>""", unsafe_allow_html=True)
        with col2:
            st.markdown(f"""<div class="card"><div class="metric-title">Cobertura Média</div><div class="metric-value">{kpis['Cobertura Média (dias)']} dias</div></div>""", unsafe_allow_html=True)
        with col3:
            st.markdown(f"""<div class="card"><div class="metric-title">Giro de Estoque</div><div class="metric-value">{kpis['Giro de Estoque']}</div></div>""", unsafe_allow_html=True)

        col4, col5, col6 = st.columns(3)
        with col4:
            st.markdown(f"""<div class="card"><div class="metric-title">Produtos com Excesso</div><div class="metric-value">{kpis['Produtos com Excesso']}</div></div>""", unsafe_allow_html=True)
        with col5:
            st.markdown(f"""<div class="card"><div class="metric-title">Validade Crítica</div><div class="metric-value">{kpis['Validade Crítica (<5 dias)']}</div></div>""", unsafe_allow_html=True)
        with col6:
            st.markdown(f"""<div class="card"><div class="metric-title">Eficiência de Compras</div><div class="metric-value">{kpis['Eficiência de Compras (%)']}%</div></div>""", unsafe_allow_html=True)

    elif pagina == "Previsões":
        st.subheader("Previsão de Consumo Futuro")
        produto_prev = st.selectbox("Produto para previsão", df['Produto'].unique())
        prever_consumo(df, produto_prev)

        st.subheader("Simulação de Estoque")
        produto_sim = st.selectbox("Produto para simular", controle['Produto'].unique(), key="simular")
        novo_consumo = st.number_input("Novo consumo diário", min_value=0.1, value=1.0)
        if st.button("Simular"):
            simular_estoque(controle, produto_sim, novo_consumo)

        st.subheader("📊 Visualização de Previsões")
        gerar_graficos(df, controle)

    elif pagina == "Compras":
        st.subheader("Sugestão Inteligente de Compras")
        sugestao = controle[controle['Abaixo do Mínimo']].sort_values(
            by=['Dias Restantes', 'Consumo Médio Diário'],
        ascending=[True, False]
        )
        if not sugestao.empty:
            st.dataframe(sugestao[['Produto', 'Estoque Atual', 'Estoque Mínimo', 'Dias Restantes', 'Sugestão de Compra']])
        else:
            st.info("Nenhum produto abaixo do mínimo.")

        st.subheader("Registrar Decisão")
        registrar_decisao_usuario(controle)

        st.subheader("Sugestão de Promoções")
        promocoes = sugerir_promocoes(controle)
        if not promocoes.empty:
            st.dataframe(promocoes)
        else:
            st.info("Nenhum produto com critérios suficientes para promoção.")

        st.subheader("📊 Visualização de Compras")
        gerar_graficos(df, controle)

    elif pagina == "Validade":
        st.subheader("Produtos com Validade Crítica (<15 dias)")
        validade_critica = verificar_validade(df)
        if not validade_critica.empty:
            st.dataframe(validade_critica[['Produto', 'Validade', 'Dias para Vencer']])
        else:
            st.info("Nenhum produto com validade crítica.")

        st.subheader("📊 Visualização de Validade")
        gerar_graficos(df, controle)

    elif pagina == "Relatórios":
        st.subheader("Exportar Relatório")
        output = exportar_relatorio(df, controle)
        st.subheader("Enviar relatório por e-mail")
        enviar_relatorio_por_email(output)

        st.subheader("📊 Visualização do Relatório")
        gerar_graficos(df, controle)

    elif pagina == "Previsão ML":
        st.subheader("Previsão de Demanda com Machine Learning")
        produto_ml = st.selectbox("Produto para prever com ML", df['Produto'].unique(), key="ml")
        prever_demanda_ml(df, produto_ml)

        st.subheader("📊 Visualização de Demanda ML")
        gerar_graficos(df, controle)
