import streamlit as st
from banco import conexao_banco

def tela_produtos():
    st.title("Produtos")
    st.write("Gerencie os Produtos da loja.")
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

    # pesquisa no banco
    conexao, cursor = conexao_banco()

    cursor.execute(
        """
        SELECT * FROM produtos
        WHERE nome LIKE ? OR categoria LIKE ?
    """, (f"%{pesquisa}%", f"%{pesquisa}%"))
    
    produtos = cursor.fetchall()
    conexao.close()

    # mensagem de exclusão
    if "mensagem_produto" in st.session_state:
        st.sucess(st.session_state.pop("mensagem_produto"))

    # cabeçalho
    colunas = st.columns([3, 2, 1.5, 1, 1, 1])

    colunas[0].write("**Produto")
    colunas[1].write("**Categoria**")
    colunas[2].write("**Preço**")
    colunas[3].write("**Estoque**")

st.divider()

# mostra os produtos
for id_produto, nome, categoria, preco, estoque in produtos:

    colunas = st.columns([3, 2, 1.5, 1, 1,1 ])

    colunas[0].write(nome)
    colunas[1].write(categoria)
    colunas[2].write(f"R$ {preco:.2f}".replace(".", ","))
    colunas[3].write(estoque)

    