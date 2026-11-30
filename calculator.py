from models import Produto


def analisar_item(produto: Produto) -> tuple[str, float, float, bool]:
    bruto = produto.preco * produto.estoque
    com_desconto = bruto > 1000.0
    final = bruto * 0.90 if com_desconto else bruto
    return produto.nome, bruto, final, com_desconto
