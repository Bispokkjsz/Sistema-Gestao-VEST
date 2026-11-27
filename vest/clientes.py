import streamlit as st
from banco import conexao_banco


def tela_clientes():

    st.title("Clientes")
    st.write("Consulte os clientes cadastrados na V’ÉST.")
    st.divider()

    conexao, cursor = conexao_banco()

    # Total de clientes
    cursor.execute("SELECT COUNT(*) FROM clientes")
    total_clientes = cursor.fetchone()[0]

    st.metric("Total de clientes", total_clientes, border=True)

    # Pesquisa de clientes
    pesquisa = st.text_input(
        "Pesquisar cliente",
        placeholder="Digite o nome, e-mail ou telefone"
    )

    sql = """
        SELECT id, nome, email, telefone FROM clientes
        WHERE nome LIKE ? OR email LIKE ? OR telefone LIKE ?
        ORDER BY id
    """

    valor = f"%{pesquisa}%"

    cursor.execute(sql, (valor, valor, valor))

    clientes = cursor.fetchall()
    conexao.close()

    # Exibição dos clientes
    dados = []

    for id_cliente, nome, email, telefone in clientes:
        dados.append({
            "ID": id_cliente,
            "Nome": nome,
            "E-mail": email,
            "Telefone": telefone
        })

    if len(clientes) > 0:

        st.dataframe(
            dados,
            hide_index=True,
            use_container_width=True,
            column_config={
                "ID": st.column_config.NumberColumn(width=60),
                "Nome": st.column_config.TextColumn(width="medium"),
                "E-mail": st.column_config.TextColumn(width="large"),
                "Telefone": st.column_config.TextColumn(width="medium")
            }
        )

        st.caption(f"{len(clientes)} clientes encontrados.")

    else:
        st.info("Nenhum cliente encontrado.")
