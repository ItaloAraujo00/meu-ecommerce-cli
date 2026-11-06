from data import carregar_produtos


def analisar_item(produto):
    nome = produto.get("nome")
    preco = produto.get("preco", 0.0)
    estoque = produto.get("estoque", 0)

    valor_bruto = preco * estoque
    if estoque > 10:
        valor_final = valor_bruto * 0.90
        tem_desconto = True
    else:
        valor_final = valor_bruto
        tem_desconto = False
    return nome, valor_bruto, valor_final, tem_desconto
