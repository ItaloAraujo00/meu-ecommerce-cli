from data import carregar_produtos, salvar_produtos


def cadastrar_produto(nome: str, preco_str: str, estoque_str: str) -> tuple[bool, str]:

    if not nome.strip() or nome.strip().isdigit():
        return False, "o nome nao pode esta vazio ou conter apenas numeros"

    try:
        preco = float(preco_str)
        if preco < 0:
            return False, "o preco nao pode ser negativo"
    except ValueError:
        return (False, "Preco invalido. digite apenas números (ex: 150.50 ou 150).")

    try:
        estoque = int(estoque_str)
        if estoque < 0:
            return False, "O estoque não pode ser negativo."
    except ValueError:
        return (False, "Estoque invalido, digite apenas numeros inteiros (ex: 10)")

    catalogo = carregar_produtos()

    novo_id = len(catalogo) + 1
    novo_produto = {
        "id": novo_id,
        "nome": nome.strip(),
        "preco": preco,
        "estoque": estoque,
    }

    catalogo.append(novo_produto)
    salvar_produtos(catalogo)

    return True, f"Produto '{nome}' cadastrado com sucesso!"


def atualizar_produto(
    id_produto: int, novo_nome: str, novo_preco_str: str, novo_estoque_str: str
) -> tuple[bool, str]:

    if not novo_nome.strip() or novo_nome.strip().isdigit():
        return False, " O nome não pode estar vazio ou conter apenas números."

    try:
        preco = float(novo_preco_str)
        if preco < 0:
            return False, " O preço não pode ser negativo."
    except ValueError:
        return (
            False,
            " Preço inválido. Digite apenas números (ex: 150.50 ou 150).",
        )

    try:
        estoque = int(novo_estoque_str)
        if estoque < 0:
            return False, " O estoque não pode ser negativo."
    except ValueError:
        return (
            False,
            " Estoque inválido, digite apenas números inteiros (ex: 10).",
        )

    #  Carrega o catálogo e busca o produto pelo ID
    catalogo = carregar_produtos()
    produto_encontrado = None

    for produto in catalogo:
        if produto["id"] == id_produto:
            produto_encontrado = produto
            break

    if not produto_encontrado:
        return False, f" Produto com ID {id_produto} não foi encontrado."

    produto_encontrado["nome"] = novo_nome.strip()
    produto_encontrado["preco"] = preco
    produto_encontrado["estoque"] = estoque

    salvar_produtos(catalogo)

    return True, f" Produto ID {id_produto} atualizado com sucesso!"


def deletar_produto(id_produto: int) -> tuple[bool, str]:

    catalogo = carregar_produtos()

    novo_catalogo = [p for p in catalogo if p.get("id") != id_produto]

    if len(novo_catalogo) == len(catalogo):
        return False, f" Produto com ID {id_produto} não foi encontrado."

    salvar_produtos(novo_catalogo)

    return True, f" Produto ID {id_produto} deletado com sucesso!"
