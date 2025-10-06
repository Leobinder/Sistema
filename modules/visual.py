import streamlit as st

def aplicar_estilo():
    st.markdown("""
        <style>
        /* 🌐 Corpo do App */
        .stApp {
            background-color: #F4F6F9;
            font-family: 'Segoe UI', sans-serif;
        }

        /* 🧭 Sidebar */
        div[data-testid="stSidebar"] {
            background: linear-gradient(135deg, #6C63FF, #5145CD);
            color: white;
            padding: 20px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }

        /* 📌 Título alternativo */
        .logo-alternativo {
            font-size: 22px;
            font-weight: bold;
            color: #FFFFFF;
            margin-bottom: 30px;
        }

        /* 🧭 Navegação personalizada */
        .menu-navegacao {
            list-style-type: none;
            padding-left: 0;
        }

        .menu-navegacao li {
            font-weight: 600;
            font-size: 16px;
            color: #FFFFFF;
            padding: 10px 0;
            border-bottom: 1px solid rgba(255,255,255,0.2);
            cursor: pointer;
            transition: color 0.3s ease;
        }

        .menu-navegacao li:hover {
            color: #FFD700;
        }

        /* 📌 Rodapé fixo na sidebar */
        .rodape-sidebar {
            margin-top: auto;
            font-size: 0.8rem;
            color: #f0f0f0;
            padding-top: 20px;
            border-top: 1px solid rgba(255,255,255,0.3);
        }

        /* 📊 Cards Visuais */
        .card {
            background: linear-gradient(135deg, #6C63FF, #A084E8);
            border-radius: 12px;
            padding: 20px;
            color: white;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
            text-align: center;
            margin-bottom: 20px;
            transition: transform 0.2s ease;
        }

        .card:hover {
            transform: scale(1.02);
        }

        .metric-title {
            font-size: 18px;
            font-weight: bold;
        }

        .metric-value {
            font-size: 32px;
            font-weight: bold;
        }

        /* 📥 Botões */
        .stButton>button {
            background-color: #6C63FF;
            color: white;
            border-radius: 8px;
            padding: 0.6em 1.2em;
            font-weight: 500;
            border: none;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }

        .stButton>button:hover {
            background-color: #5145CD;
            transition: 0.3s ease;
        }

        /* 🧾 Inputs */
        input, textarea {
            background-color: #ECF0F1 !important;
            color: #2C3E50 !important;
            border-radius: 6px;
            border: 1px solid #BDC3C7 !important;
            padding: 0.4em;
        }

        /* 📊 DataFrames */
        .stDataFrame {
            background-color: white;
            border: 1px solid #D5D8DC;
            border-radius: 10px;
            padding: 10px;
        }

        /* 📈 Métricas */
        .stMetric {
            background-color: #FFFFFF;
            border: 1px solid #D5D8DC;
            border-radius: 10px;
            padding: 16px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.05);
            text-align: center;
        }

        /* 🧭 Separadores */
        hr {
            border: none;
            height: 1px;
            background-color: #D5D8DC;
            margin: 20px 0;
        }

        /* 🧼 Rodapé padrão do Streamlit */
        footer, .css-1v3fvcr, .css-164nlkn {
            visibility: hidden;
            height: 0px;
        }
        </style>
    """, unsafe_allow_html=True)

# Aplicar estilo
aplicar_estilo()

# Conteúdo da Sidebar
with st.sidebar:
    st.markdown('<div class="logo-alternativo">Sistema de Estoque</div>', unsafe_allow_html=True)
    st.markdown("""
        <ul class="menu-navegacao">
            <li>Visão Geral</li>
            <li>Previsões</li>
            <li>Compras</li>
            <li>Validade</li>
            <li>Relatórios</li>
            <li>Previsão ML</li>
        </ul>
        <div class="rodape-sidebar">
            Sistema de Controle de Estoque V1.0<br>
            © 2023 Sua Empresa. Todos os direitos reservados.
        </div>
    """, unsafe_allow_html=True)

# Conteúdo principal (removido título e descrição duplicados)
# st.title("Painel Principal")
# st.write("Aqui você pode visualizar os dados do estoque, métricas e relatórios.")


