import streamlit as st
from banco import criar_banco
from login import tela_login
from home import tela_home


st.set_page_config(
    page_title="V’ÉST - Sistema de Gestão",
    layout="wide",
    initial_sidebar_state="expanded"
)

criar_banco()

if "logado" not in st.session_state:
    st.session_state["logado"] = False

if "pagina" not in st.session_state:
    st.session_state["pagina"] = "Início"


if st.session_state["logado"] == False:

    tela_login()

else:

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

            if st.button(
                pagina,
                type=tipo,
                use_container_width=True
            ):
                st.session_state["pagina"] = pagina
                st.rerun()

        st.divider()

        if st.button("Sair", use_container_width=True):
            st.session_state["logado"] = False
            st.session_state["pagina"] = "Início"
            st.rerun()

    # navegação entre as telas
    if st.session_state["pagina"] == "Início":
        tela_home()

    elif st.session_state["pagina"] == "Produtos":
        st.title("Produtos")

    elif st.session_state["pagina"] == "Clientes":
        st.title("Clientes")

    elif st.session_state["pagina"] == "Pedidos":
        st.title("Pedidos")

    elif st.session_state["pagina"] == "Cadastrar":
        st.title("Cadastrar")





