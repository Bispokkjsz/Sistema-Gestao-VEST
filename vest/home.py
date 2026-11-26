
import streamlit as st
from banco import conexao_banco
from datetime import date


def tela_home():

    conexao, cursor = conexao_banco()

    # quantidade de produtos
    cursor.execute("SELECT COUNT(*) FROM produtos")
    total_produtos = cursor.fetchone()[0]

    # quantidade de clientes
    cursor.execute("SELECT COUNT(*) FROM clientes")
    total_clientes = cursor.fetchone()[0]

    # quantidade de pedidos
    cursor.execute("SELECT COUNT(*) FROM pedidos")
    total_pedidos = cursor.fetchone()[0]

    # valor total das vendas
    cursor.execute("""
        SELECT COALESCE(SUM(total), 0)
        FROM pedidos
        WHERE status != 'Cancelado'
    """)

    total_vendas = cursor.fetchone()[0]

    # título da página
    st.title("Visão geral")
    st.write("Bem-vindo ao sistema de gestão da V’ÉST.")

    st.divider()

    # primeira linha de indicadores
    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Produtos cadastrados",
            total_produtos,
            border=True
        )

    with col2:
        st.metric(
            "Clientes cadastrados",
            total_clientes,
            border=True
        )

    # segunda linha de indicadores
    col3, col4 = st.columns(2)

    with col3:
        st.metric(
            "Total de pedidos",
            total_pedidos,
            border=True
        )

    with col4:
        st.metric(
            "Total em vendas",
            f"R$ {total_vendas:.2f}".replace(".", ","),
            border=True
        )

    st.divider()

    # vendas mensais
    ano = str(date.today().year)

    cursor.execute("""
        SELECT strftime('%m', data), SUM(total)
        FROM pedidos
        WHERE strftime('%Y', data) = ?
        AND status != 'Cancelado'
        GROUP BY strftime('%m', data)
    """, (ano,))

    vendas = dict(cursor.fetchall())

    meses = [
        "01 - Jan", "02 - Fev", "03 - Mar",
        "04 - Abr", "05 - Mai", "06 - Jun",
        "07 - Jul", "08 - Ago", "09 - Set",
        "10 - Out", "11 - Nov", "12 - Dez"
    ]

    valores = []

    for mes in meses:
        numero = mes[:2]
        valores.append(vendas.get(numero, 0))

    dados = {
        "Mês": meses,
        "Vendas": valores
    }

    # gráfico
    with st.container(border=True):

        st.subheader("Vendas mensais")
        st.caption(f"Desempenho de vendas em {ano}")

        st.bar_chart(
            dados,
            x="Mês",
            y="Vendas",
            color="#A88B72",
            height=300
        )

    conexao.close()
