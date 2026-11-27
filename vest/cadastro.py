import streamlit as st
from banco import conexao_banco


def tela_cadastro():

    id_produto = st.session_state.get("produto_editar")

    nome_atual = ""
    categoria_atual = "Camisetas"
    preco_atual = 0.01
    estoque_atual = 0

    categorias = [
        "Camisetas",
        "Calças",
        "Jaquetas",
        "Moletons",
        "Camisas",
        "Acessórios"
    ]

    # Verifica se é cadastro ou edição
    if id_produto is None:
        st.title("Cadastrar produto")
        st.write("Adicione um novo produto à sua loja.")

    else:
        st.title("Editar produto")
        st.write("Atualize as informações do produto.")

        conexao, cursor = conexao_banco()

        sql = "SELECT nome, categoria, preco, estoque FROM produtos WHERE id = ?"

        cursor.execute(sql, (id_produto,))

        produto = cursor.fetchone()
        conexao.close()

        if produto is None:
            st.error("Produto não encontrado.")
            return

        nome_atual, categoria_atual, preco_atual, estoque_atual = produto

    st.divider()

    # Formulário
    with st.form(f"formulario_produto_{id_produto}"):

        nome = st.text_input(
            "Nome do produto",
            value=nome_atual
        )

        categoria = st.selectbox(
            "Categoria",
            categorias,
            index=categorias.index(categoria_atual)
        )

        col1, col2 = st.columns(2)

        with col1:
            preco = st.number_input(
                "Preço (R$)",
                min_value=0.01,
                value=float(preco_atual),
                step=0.01,
                format="%.2f"
            )

        with col2:
            estoque = st.number_input(
                "Estoque",
                min_value=0,
                value=int(estoque_atual),
                step=1
            )

        if id_produto is None:
            botao = "Cadastrar produto"
        else:
            botao = "Salvar alterações"

        salvar = st.form_submit_button(
            botao,
            type="primary",
            use_container_width=True
        )

        if salvar:

            if nome.strip() == "":
                st.error("O nome do produto é obrigatório.")

            elif preco <= 0 or estoque < 0:
                st.error("Informe valores válidos.")

            else:
                conexao, cursor = conexao_banco()

                # Cadastrar produto
                if id_produto is None:

                    sql = """
                        INSERT INTO produtos
                        (nome, categoria, preco, estoque)
                        VALUES (?, ?, ?, ?)
                    """

                    valores = (nome.strip(), categoria, preco, estoque)

                    cursor.execute(sql, valores)

                    mensagem = "Produto cadastrado com sucesso!"

                # Editar produto
                else:

                    sql = """
                        UPDATE produtos
                        SET nome = ?, categoria = ?, preco = ?, estoque = ?
                        WHERE id = ?
                    """

                    valores = (nome.strip(), categoria, preco, estoque, id_produto)

                    cursor.execute(sql, valores)

                    mensagem = "Produto atualizado com sucesso!"

                conexao.commit()
                conexao.close()

                st.session_state["mensagem_produto"] = mensagem
                st.session_state["produto_editar"] = None
                st.session_state["pagina"] = "Produtos"
                st.rerun()

    # Cancelar operação
    if st.button("Cancelar"):
        st.session_state["produto_editar"] = None
        st.session_state["pagina"] = "Produtos"
        st.rerun()
