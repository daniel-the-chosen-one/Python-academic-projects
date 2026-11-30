import sqlite3

NOME_BANCO = "loja.db"


def criar_tabela(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tb_produto (
            codigo INTEGER PRIMARY KEY,
            descricao TEXT NOT NULL,
            categoria TEXT NOT NULL,
            quantidade INTEGER NOT NULL,
            preco REAL NOT NULL
        )
    """)


def cadastrar_produto(conexao, cursor):
    print("\n--- CADASTRAR PRODUTO ---")

    try:
        codigo = int(input("Código: "))
        descricao = input("Descrição: ").strip()
        categoria = input("Categoria: ").strip()
        quantidade = int(input("Quantidade: "))
        preco = float(input("Preço: ").replace(",", "."))

        if not descricao or not categoria:
            print("A descrição e a categoria não podem ficar vazias.")
            return

        cursor.execute("""
            INSERT INTO tb_produto (codigo, descricao, categoria, quantidade, preco)
            VALUES (?, ?, ?, ?, ?)
        """, (codigo, descricao, categoria, quantidade, preco))

        conexao.commit()
        print("Produto cadastrado com sucesso!")

    except ValueError:
        print("Entrada inválida. Confira o código, a quantidade e o preço.")
    except sqlite3.IntegrityError:
        print("Não foi possível cadastrar. Esse código já está cadastrado ou algum campo obrigatório está inválido.")


def consultar_produtos(cursor):
    print("\n--- PRODUTOS CADASTRADOS ---")

    cursor.execute("""
        SELECT codigo, descricao, categoria, quantidade, preco
        FROM tb_produto
        ORDER BY codigo
    """)
    produtos = cursor.fetchall()

    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    for produto in produtos:
        codigo, descricao, categoria, quantidade, preco = produto
        print("-" * 45)
        print(f"Código: {codigo}")
        print(f"Descrição: {descricao}")
        print(f"Categoria: {categoria}")
        print(f"Quantidade: {quantidade}")
        print(f"Preço: R$ {preco:.2f}")

    print("-" * 45)


def atualizar_produto(conexao, cursor):
    print("\n--- ATUALIZAR PRODUTO ---")

    try:
        codigo = int(input("Informe o código do produto que deseja atualizar: "))

        cursor.execute(
            "SELECT codigo FROM tb_produto WHERE codigo = ?",
            (codigo,)
        )
        if cursor.fetchone() is None:
            print("Produto não encontrado.")
            return

        descricao = input("Nova descrição: ").strip()
        categoria = input("Nova categoria: ").strip()
        quantidade = int(input("Nova quantidade: "))
        preco = float(input("Novo preço: ").replace(",", "."))

        if not descricao or not categoria:
            print("A descrição e a categoria não podem ficar vazias.")
            return

        cursor.execute("""
            UPDATE tb_produto
            SET descricao = ?, categoria = ?, quantidade = ?, preco = ?
            WHERE codigo = ?
        """, (descricao, categoria, quantidade, preco, codigo))

        conexao.commit()
        print("Produto atualizado com sucesso!")

    except ValueError:
        print("Entrada inválida. Confira a quantidade e o preço informados.")


def excluir_produto(conexao, cursor):
    print("\n--- EXCLUIR PRODUTO ---")

    try:
        codigo = int(input("Informe o código do produto que deseja excluir: "))

        cursor.execute(
            "DELETE FROM tb_produto WHERE codigo = ?",
            (codigo,)
        )
        conexao.commit()

        if cursor.rowcount > 0:
            print("Produto excluído com sucesso!")
        else:
            print("Produto não encontrado.")

    except ValueError:
        print("Código inválido. Digite um número inteiro.")


def executar_sistema():
    conexao = None
    cursor = None

    try:
        conexao = sqlite3.connect(NOME_BANCO)
        cursor = conexao.cursor()
        criar_tabela(cursor)
        conexao.commit()

        while True:
            print("\n========= SISTEMA DE CADASTRO DE PRODUTOS =========")
            print("1 - Cadastrar produto")
            print("2 - Consultar produtos")
            print("3 - Atualizar produto")
            print("4 - Excluir produto")
            print("5 - Sair")

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                cadastrar_produto(conexao, cursor)
            elif opcao == "2":
                consultar_produtos(cursor)
            elif opcao == "3":
                atualizar_produto(conexao, cursor)
            elif opcao == "4":
                excluir_produto(conexao, cursor)
            elif opcao == "5":
                print("Encerrando o sistema...")
                break
            else:
                print("Opção inválida. Escolha uma opção de 1 a 5.")

    except sqlite3.Error as erro:
        print(f"Erro no banco de dados: {erro}")

    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()
        print("Conexão com o banco de dados encerrada.")


if __name__ == "__main__":
    executar_sistema()
