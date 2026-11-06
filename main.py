from calculator import analisar_item
from data import carregar_produtos
from services import cadastrar_produto, atualizar_produto, deletar_produto


def gerar_relatorio_geral():

    catalogo = carregar_produtos()

    if not catalogo:
        print("nenhum produto encontrado no arquivo JSON.")
        return

    print("=== RELATORIO DE ESTOQUE E DESCONTOS DO E-COMMERCE ===")
    print("-" * 55)

    for produto in catalogo:
        id_produto = produto.get("id", "id nao encontrado")
        nome, bruto, final, com_desconto = analisar_item(produto)

        print(f"Produto: [ID: {id_produto}] {nome}")
        print(f" - valor bruto em estoque: R$ {bruto:.2f}")

        if com_desconto:
            print(f" - valor com desconto (10%): R% {final:.2f}")
        else:
            print(f"- valor final (sem desconto): R$ {final:.2f}")
        print("-" * 55)


def menu_cadastro():

    print("\n=== CADASTRO DE NOVO PRODUTO ===")
    nome = input("Digite o nome do produto: ")
    preco_str = input("Digite o preço unitario (ex 150.50): ")
    estoque_str = input("Digite a quantidade em estoque (ex: 10): ")

    sucesso, mensagem = cadastrar_produto(nome, preco_str, estoque_str)
    print(f"\n{mensagem}")


def menu_atualizacao():
    """Interface de terminal para atualizar um produto existente."""
    print("\n=== ATUALIZAR PRODUTO ===")
    gerar_relatorio_geral()

    id_str = input("\nDigite o ID do produto que deseja atualizar: ").strip()

    try:
        id_produto = int(id_str)
    except ValueError:
        print("\n ID inválido. Digite apenas números inteiros.")
        return

    novo_nome = input("Digite o novo nome do produto: ")
    novo_preco_str = input("Digite o novo preço unitário (ex: 150.50): ")
    novo_estoque_str = input("Digite a nova quantidade em estoque (ex: 10): ")

    sucesso, mensagem = atualizar_produto(
        id_produto, novo_nome, novo_preco_str, novo_estoque_str
    )
    print(f"\n{mensagem}")


def menu_delecao():
    """Interface de terminal para deletar um produto pelo ID."""
    print("\n=== DELETAR PRODUTO ===")
    gerar_relatorio_geral()

    id_str = input(
        "\nDigite o ID do produto que deseja DELETAR permanentemente: "
    ).strip()

    try:
        id_produto = int(id_str)
    except ValueError:
        print("\n ID inválido. Digite apenas números inteiros.")
        return

    sucesso, mensagem = deletar_produto(id_produto)
    print(f"\n{mensagem}")


def main():

    while True:
        print("\n===============================")
        print("    SISTEMA E-COMMERCE CLI     ")
        print("===============================")
        print("1. Ver Relatório de Produtos")
        print("2. Cadastrar Novo Produto")
        print("3. Atualizar Produto")
        print("4. Deletar Produto")
        print("5. Sair")

        opcao = input("\nEscolha uma opção (1-5): ").strip()

        if opcao == "1":
            gerar_relatorio_geral()
        elif opcao == "2":
            menu_cadastro()
        elif opcao == "3":
            menu_atualizacao()
        elif opcao == "4":
            menu_delecao()
        elif opcao == "5":
            print("\nSaindo do sistema. Até logo! ")
            break
        else:
            print("\n Opção inválida! Escolha entre 1 e 5.")


if __name__ == "__main__":
    main()
