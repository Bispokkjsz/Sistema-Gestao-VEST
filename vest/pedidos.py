import streamlit as st
from banco import conexao_banco
from datetime import date


# Cadastro de pedidos
def cadastrar_pedido():

    conexao, cursor = conexao_banco()

    cursor.execute("SELECT id, nome FROM clientes")
    clientes = dict(cursor.fetchall())

    cursor.execute("SELECT id, nome FROM produtos WHERE estoque > 0")
    produtos = dict(cursor.fetchall())

    conexao.close()

    with st.expander("Novo pedido"):

        if not clientes or not produtos:
            st.warning("Não existem clientes ou produtos disponíveis.")
            return

        cliente = st.selectbox(
            "Cliente",
            list(clientes),
            format_func=lambda id: clientes[id]
        )

        produto = st.selectbox(
            "Produto",
            list(produtos),
            format_func=lambda id: produtos[id]
        )

        conexao, cursor = conexao_banco()

        cursor.execute(
            "SELECT preco, estoque FROM produtos WHERE id = ?",
            (produto,)
        )

        preco, estoque = cursor.fetchone()
        conexao.close()

        st.caption(f"Estoque disponível: {estoque}")

        quantidade = st.number_input(
            "Quantidade",
            min_value=1,
            max_value=estoque,
            step=1
        )

        total = round(preco * quantidade, 2)

        st.metric("Valor total", f"R$ {total:.2f}".replace(".", ","))

        if st.button("Registrar pedido", type="primary"):

            conexao, cursor = conexao_banco()

            with conexao:

                cursor.execute("""
                    UPDATE produtos
                    SET estoque = estoque - ?
                    WHERE id = ? AND estoque >= ?
                """, (quantidade, produto, quantidade))

                if cursor.rowcount == 0:
                    st.error("Estoque insuficiente.")

                else:

                    sql = """
                        INSERT INTO pedidos
                        (cliente_id, data, total, status)
                        VALUES (?, ?, ?, ?)
                    """

                    valores = (
                        cliente,
                        date.today().isoformat(),
                        total,
                        "Em preparo"
                    )

                    cursor.execute(sql, valores)

                    pedido_id = cursor.lastrowid

                    cursor.execute("""
                        INSERT INTO itens_pedido
                        (pedido_id, produto_id, quantidade, preco)
                        VALUES (?, ?, ?, ?)
                    """, (pedido_id, produto, quantidade, preco))

            sucesso = cursor.rowcount > 0
            conexao.close()

            if sucesso:
                st.session_state["mensagem_pedido"] = "Pedido registrado!"
                st.rerun()


# Atualização do status
def atualizar_pedido():

    conexao, cursor = conexao_banco()

    cursor.execute("""
        SELECT id, status FROM pedidos
        WHERE status IN ('Em preparo', 'Em transporte')
    """)

    pedidos = dict(cursor.fetchall())
    conexao.close()

    with st.expander("Atualizar status"):

        if not pedidos:
            st.info("Nenhum pedido em andamento.")
            return

        pedido = st.selectbox("Número do pedido", list(pedidos))

        status_atual = pedidos[pedido]

        st.write(f"Status atual: {status_atual}")

        if status_atual == "Em preparo":
            opcoes = ["Em transporte", "Cancelado"]
        else:
            opcoes = ["Entregue", "Cancelado"]

        status = st.selectbox("Novo status", opcoes)

        if st.button("Atualizar pedido", type="primary"):

            conexao, cursor = conexao_banco()

            with conexao:

                cursor.execute("""
                    UPDATE pedidos SET status = ?
                    WHERE id = ? AND status = ?
                """, (status, pedido, status_atual))

                atualizado = cursor.rowcount > 0

                # Devolve os produtos ao estoque
                if atualizado and status == "Cancelado":

                    cursor.execute("""
                        SELECT produto_id, quantidade
                        FROM itens_pedido WHERE pedido_id = ?
                    """, (pedido,))

                    itens = cursor.fetchall()

                    for produto, quantidade in itens:

                        cursor.execute("""
                            UPDATE produtos
                            SET estoque = estoque + ?
                            WHERE id = ?
                        """, (quantidade, produto))

            conexao.close()

            if atualizado:
                st.session_state["mensagem_pedido"] = "Pedido atualizado!"
                st.rerun()

            else:
                st.warning("O pedido já foi alterado. Atualize a página.")


# Tela principal de pedidos
def tela_pedidos():

    st.title("Pedidos")
    st.write("Gerencie os pedidos da sua loja.")
    st.divider()

    if "mensagem_pedido" in st.session_state:
        st.success(st.session_state.pop("mensagem_pedido"))

    conexao, cursor = conexao_banco()

    cursor.execute("SELECT COUNT(*) FROM pedidos")
    total = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM pedidos
        WHERE status IN ('Em preparo', 'Em transporte')
    """)

    andamento = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM pedidos
        WHERE status = 'Entregue'
    """)

    entregues = cursor.fetchone()[0]

    conexao.close()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total de pedidos", total, border=True)
    col2.metric("Em andamento", andamento, border=True)
    col3.metric("Entregues", entregues, border=True)

    cadastrar_pedido()

    st.divider()
    st.subheader("Histórico de pedidos")

    pesquisa = st.text_input(
        "Pesquisar pedido",
        placeholder="Digite o nome do cliente"
    )

    conexao, cursor = conexao_banco()

    cursor.execute("""
        SELECT pedidos.id, clientes.nome, pedidos.data,
               pedidos.total, pedidos.status
        FROM pedidos
        JOIN clientes ON pedidos.cliente_id = clientes.id
        WHERE clientes.nome LIKE ?
        ORDER BY pedidos.id DESC
    """, (f"%{pesquisa}%",))

    pedidos = cursor.fetchall()
    conexao.close()

    dados = []

    for id_pedido, cliente, data, total, status in pedidos:

        dados.append({
            "ID": id_pedido,
            "Cliente": cliente,
            "Data": data,
            "Total": f"R$ {total:.2f}".replace(".", ","),
            "Status": status
        })

    if dados:

        st.dataframe(
            dados,
            hide_index=True,
            use_container_width=True,
            column_config={
                "ID": st.column_config.NumberColumn(width=60)
            }
        )

        st.caption(f"{len(dados)} pedidos encontrados.")

    else:
        st.info("Nenhum pedido encontrado.")

    atualizar_pedido()
