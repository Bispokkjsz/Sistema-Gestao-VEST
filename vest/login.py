import streamlit as st


def tela_login():

    col1, col2, col3 = st.columns([1, 1.5, 1])

    with col2:

        st.title("V’ÉST", text_alignment="center")

        st.text(
            "Sistema de Gestão",
            text_alignment="center"
        )

        with st.form("login"):

            st.subheader("Bem-vindo")
            st.caption("Entre com seus dados para continuar.")

            email = st.text_input(
                "E-mail",
                placeholder="seuemail@exemplo.com"
            )

            cpf = st.text_input(
                "CPF",
                placeholder="000.000.000-00"
            )

            senha = st.text_input(
                "Senha",
                placeholder="Digite sua senha",
                type="password"
            )

            entrar = st.form_submit_button(
                "Entrar no sistema",
                type="primary",
                use_container_width=True
            )

            if entrar:
                st.session_state["logado"] = True
                st.rerun()

        st.caption("Acesso exclusivo para funcionários.")
