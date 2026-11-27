import streamlit as st
from banco import conexao_banco


def tela_produtos():

    st.title("Produtos")
    st.write("Gerencie os produtos da sua loja.")
    st.divider()

    col1, col2 = st.columns([3, 1])

    with col1:
        pesquisa = st.text_input(
            "Pesquisar",
            placeholder="Nome ou categoria do produto"
        )

    with col2:
        st.write("")
        if st.button("Novo produto", type="primary", use_container_width=True):
            st.session_state["produto_editar"] = None
            st.session_state["pagina"] = "Cadastrar"
            st.rerun()

    # Pesquisa no banco
    conexao, cursor = conexao_banco()

    cursor.execute("""
        SELECT * FROM produtos
        WHERE nome LIKE ? OR categoria LIKE ?
    """, (f"%{pesquisa}%", f"%{pesquisa}%"))

    produtos = cursor.fetchall()
    conexao.close()

    # Mensagem de exclusão
    if "mensagem_produto" in st.session_state:
        st.success(st.session_state.pop("mensagem_produto"))

    # Cabeçalho
    colunas = st.columns([3, 2, 1.5, 1, 1, 1])

    colunas[0].write("**Produto**")
    colunas[1].write("**Categoria**")
    colunas[2].write("**Preço**")
    colunas[3].write("**Estoque**")

    st.divider()

    # Exibição dos produtos
    for id_produto, nome, categoria, preco, estoque in produtos:

        colunas = st.columns([3, 2, 1.5, 1, 1, 1])

        colunas[0].write(nome)
        colunas[1].write(categoria)
        colunas[2].write(f"R$ {preco:.2f}".replace(".", ","))
        colunas[3].write(estoque)

        with colunas[4]:
            if st.button("Editar", key=f"editar_{id_produto}"):
                st.session_state["produto_editar"] = id_produto
                st.session_state["pagina"] = "Cadastrar"
                st.rerun()

        with colunas[5]:
            if st.button("Excluir", key=f"excluir_{id_produto}"):

                conexao, cursor = conexao_banco()

                cursor.execute("""
                    SELECT COUNT(*) FROM itens_pedido
                    WHERE produto_id = ?
                """, (id_produto,))

                if cursor.fetchone()[0] > 0:
                    st.warning("Este produto possui pedidos vinculados.")
                    conexao.close()

                else:
                    cursor.execute(
                        "DELETE FROM produtos WHERE id = ?",
                        (id_produto,)
                    )

                    conexao.commit()
                    conexao.close()

                    st.session_state["mensagem_produto"] = "Produto excluído!"
                    st.rerun()

    st.divider()

    st.caption(f"{len(produtos)} produtos encontrados.")

    if len(produtos) == 0:
        st.info("Nenhum produto encontrado.")

