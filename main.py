from calculator import analisar_item
from database import criar_banco_e_tabelas
from services import (
    atualizar_produto,
    cadastrar_produto,
    deletar_produto,
    listar_produtos,
)


def gerar_relatorio_geral():
    catalogo = listar_produtos()

    if not catalogo:
        print("\nNenhum produto encontrado no banco de dados.")
        return

    print("\n=== RELATORIO DE ESTOQUE E DESCONTOS DO E-COMMERCE ===")
    print("-" * 55)

    for produto in catalogo:
        nome, bruto, final, com_desconto = analisar_item(produto)

        print(f"Produto: [ID: {produto.id}] {nome}")
        print(f"  - Valor Bruto do Estoque: R$ {bruto:.2f}")

        if com_desconto:
            print(f"  - Valor COM Desconto (10%): R$ {final:.2f}")
        else:
            print(f"  - Valor Final (Sem desconto): R$ {final:.2f}")

        print("-" * 55)


def menu_cadastro():
    print("\n=== CADASTRO DE NOVO PRODUTO ===")
    nome = input("Digite o nome do produto: ")
    preco_str = input("Digite o preco unitario (ex: 150.50): ")
    estoque_str = input("Digite a quantidade em estoque (ex: 10): ")

    _, mensagem = cadastrar_produto(nome, preco_str, estoque_str)
    print(f"\n{mensagem}")


def menu_atualizacao():
    print("\n=== ATUALIZAR PRODUTO ===")
    gerar_relatorio_geral()

    id_str = input("\nDigite o ID do produto que deseja atualizar: ").strip()

    try:
        id_produto = int(id_str)
    except ValueError:
        print("\nID invalido. Digite apenas numeros inteiros.")
        return

    novo_nome = input("Digite o novo nome do produto: ")
    novo_preco_str = input("Digite o novo preco unitario (ex: 150.50): ")
    novo_estoque_str = input("Digite a nova quantidade em estoque (ex: 10): ")

    _, mensagem = atualizar_produto(
        id_produto, novo_nome, novo_preco_str, novo_estoque_str
    )
    print(f"\n{mensagem}")


def menu_delecao():
    print("\n=== DELETAR PRODUTO ===")
    gerar_relatorio_geral()

    id_str = input(
        "\nDigite o ID do produto que deseja DELETAR permanentemente: "
    ).strip()

    try:
        id_produto = int(id_str)
    except ValueError:
        print("\nID invalido. Digite apenas numeros inteiros.")
        return

    _, mensagem = deletar_produto(id_produto)
    print(f"\n{mensagem}")


def main():
    criar_banco_e_tabelas()

    while True:
        print("\n===============================")
        print("    SISTEMA E-COMMERCE CLI     ")
        print("===============================")
        print("1. Ver Relatorio de Produtos")
        print("2. Cadastrar Novo Produto")
        print("3. Atualizar Produto")
        print("4. Deletar Produto")
        print("5. Sair")

        opcao = input("\nEscolha uma opcao (1-5): ").strip()

        if opcao == "1":
            gerar_relatorio_geral()
        elif opcao == "2":
            menu_cadastro()
        elif opcao == "3":
            menu_atualizacao()
        elif opcao == "4":
            menu_delecao()
        elif opcao == "5":
            print("\nSaindo do sistema. Ate logo!")
            break
        else:
            print("\nOpcao invalida. Escolha entre 1 e 5.")


if __name__ == "__main__":
    main()
