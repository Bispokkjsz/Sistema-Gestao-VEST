import sqlite3

# id, nome, e-mail e telefone
clientes = [
    (1, "Mariana Oliveira", "mariana@exemplo.com", "(11) 90000-0001"),
    (2, "Lucas Ferreira", "lucas@exemplo.com", "(11) 90000-0002"),
    (3, "Ana Costa", "ana@exemplo.com", "(11) 90000-0003"),
    (4, "Gabriel Almeida", "gabriel@exemplo.com", "(11) 90000-0004"),
    (5, "Isabela Santos", "isabela@exemplo.com", "(11) 90000-0005"),
    (6, "Pedro Ribeiro", "pedro@exemplo.com", "(11) 90000-0006")
]

# id, nome, categoria, preço e estoque
produtos = [
    (1, "Camiseta Essential", "Camisetas", 89.90, 15),
    (2, "Calça Wide Leg", "Calças", 169.90, 8),
    (3, "Jaqueta Urban", "Jaquetas", 249.90, 5),
    (4, "Moletom Oversized", "Moletons", 189.90, 12),
    (5, "Camisa Linen", "Camisas", 139.90, 10),
    (6, "Calça Cargo", "Calças", 179.90, 14),
    (7, "Boné Classic", "Acessórios", 59.90, 20),
    (8, "Camiseta Basic", "Camisetas", 69.90, 25)
]

# data, cliente, produto, quantidade e status
pedidos = [
    ("2026-01-08", 1, 1, 2, "Entregue"),
    ("2026-02-05", 2, 3, 1, "Entregue"),
    ("2026-03-09", 3, 5, 2, "Entregue"),
    ("2026-04-07", 4, 8, 3, "Entregue"),
    ("2026-05-06", 5, 4, 2, "Entregue"),
    ("2026-06-04", 6, 2, 2, "Entregue"),
    ("2026-07-08", 1, 6, 3, "Entregue"),
    ("2026-08-05", 2, 7, 4, "Entregue"),
    ("2026-09-09", 3, 1, 4, "Entregue"),
    ("2026-10-07", 4, 4, 3, "Entregue"),
    ("2026-11-12", 5, 8, 2, "Cancelado"),
    ("2026-11-25", 6, 3, 2, "Em transporte")
]


# Conexão com o banco
def conexao_banco():
    conexao = sqlite3.connect("vest.db")
    cursor = conexao.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")
    return conexao, cursor


# Criação das tabelas
def criar_banco():
    conexao, cursor = conexao_banco()

    with conexao:
        cursor.execute("BEGIN")

        cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type = 'table' AND name = 'produtos'
        """)

        banco_novo = cursor.fetchone() is None

        cursor.execute("""CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            email TEXT NOT NULL,
            telefone TEXT NOT NULL DEFAULT ''
        )""")

        cursor.execute("""CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            categoria TEXT NOT NULL,
            preco REAL NOT NULL CHECK(preco > 0),
            estoque INTEGER NOT NULL CHECK(estoque >= 0)
        )""")

        cursor.execute("""CREATE TABLE IF NOT EXISTS pedidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            data TEXT NOT NULL,
            total REAL NOT NULL,
            status TEXT NOT NULL DEFAULT 'Em preparo',
            FOREIGN KEY (cliente_id) REFERENCES clientes(id)
        )""")

        cursor.execute("""CREATE TABLE IF NOT EXISTS itens_pedido (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pedido_id INTEGER NOT NULL,
            produto_id INTEGER NOT NULL,
            quantidade INTEGER NOT NULL CHECK(quantidade > 0),
            preco REAL NOT NULL,
            FOREIGN KEY (pedido_id) REFERENCES pedidos(id),
            FOREIGN KEY (produto_id) REFERENCES produtos(id)
        )""")

        # Atualiza o banco antigo com a coluna telefone
        cursor.execute("PRAGMA table_info(clientes)")
        colunas = []

        for coluna in cursor.fetchall():
            colunas.append(coluna[1])

        if "telefone" not in colunas:
            cursor.execute("""
                ALTER TABLE clientes
                ADD COLUMN telefone TEXT NOT NULL DEFAULT ''
            """)

            for id_cliente, nome, email, telefone in clientes:
                cursor.execute("""
                    UPDATE clientes SET telefone = ?
                    WHERE id = ?
                """, (telefone, id_cliente))

        # Insere os dados caso o banco seja novo
        if banco_novo:
            cursor.executemany(
                "INSERT INTO clientes (id, nome, email, telefone) VALUES (?, ?, ?, ?)",
                clientes
            )

            cursor.executemany(
                "INSERT INTO produtos VALUES (?, ?, ?, ?, ?)",
                produtos
            )

    conexao.close()


# Cadastro dos pedidos iniciais
def criar_pedidos_exemplo():
    conexao, cursor = conexao_banco()

    with conexao:
        cursor.execute("SELECT COUNT(*) FROM pedidos")

        if cursor.fetchone()[0] == 0:
            for data, cliente, produto, quantidade, status in pedidos:

                cursor.execute(
                    "SELECT preco FROM produtos WHERE id = ?",
                    (produto,)
                )

                preco = cursor.fetchone()[0]
                total = round(preco * quantidade, 2)

                cursor.execute("""
                    INSERT INTO pedidos (cliente_id, data, total, status)
                    VALUES (?, ?, ?, ?)
                """, (cliente, data, total, status))

                pedido_id = cursor.lastrowid

                cursor.execute("""
                    INSERT INTO itens_pedido
                    (pedido_id, produto_id, quantidade, preco)
                    VALUES (?, ?, ?, ?)
                """, (pedido_id, produto, quantidade, preco))

                if status != "Cancelado":
                    cursor.execute("""
                        UPDATE produtos SET estoque = estoque - ?
                        WHERE id = ?
                    """, (quantidade, produto))

    conexao.close()


if __name__ == "__main__":
    criar_banco()
    criar_pedidos_exemplo()
    print("Banco de dados atualizado com sucesso!")
