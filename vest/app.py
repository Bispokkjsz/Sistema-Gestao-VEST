import streamlit as st
from banco import criar_banco
from login import tela_login
from home import tela_home
from produtos import tela_produtos
from cadastro import tela_cadastro
from clientes import tela_clientes
from pedidos import tela_pedidos

st.set_page_config(
    page_title="V’ÉST - Sistema de Gestão",
    layout="wide",
    initial_sidebar_state="expanded"
)

criar_banco()

# Estados iniciais
if "logado" not in st.session_state:
    st.session_state["logado"] = False

if "pagina" not in st.session_state:
    st.session_state["pagina"] = "Início"

if "produto_editar" not in st.session_state:
    st.session_state["produto_editar"] = None


# Login
if st.session_state["logado"] == False:
    tela_login()

else:

    # Menu lateral
    with st.sidebar:

        st.title("V’ÉST")
        st.caption("Sistema de Gestão")
        st.divider()

        paginas = [
            "Início",
            "Produtos",
            "Clientes",
            "Pedidos",
            "Cadastrar"
        ]

        for pagina in paginas:

            if st.session_state["pagina"] == pagina:
                tipo = "primary"
            else:
                tipo = "secondary"

            if st.button(pagina, type=tipo, use_container_width=True):
                st.session_state["produto_editar"] = None
                st.session_state["pagina"] = pagina
                st.rerun()

        st.divider()

        if st.button("Sair", use_container_width=True):
            st.session_state["logado"] = False
            st.session_state["pagina"] = "Início"
            st.session_state["produto_editar"] = None
            st.rerun()

    # Navegação entre as telas
    if st.session_state["pagina"] == "Início":
        tela_home()

    elif st.session_state["pagina"] == "Produtos":
        tela_produtos()

    elif st.session_state["pagina"] == "Clientes":
        tela_clientes()

    elif st.session_state["pagina"] == "Pedidos":
        tela_pedidos()

    elif st.session_state["pagina"] == "Cadastrar":
        tela_cadastro()
