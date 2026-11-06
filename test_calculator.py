from calculator import analisar_item


def testar_analisar_item_com_desconto():

    produto_teste = {
        "id": 99,
        "nome": "Mouse Teste",
        "preco": 100.0,
        "estoque": 15,
    }

    nome, bruto, final, com_desconto = analisar_item(produto_teste)

    assert nome == "Mouse Teste"
    assert bruto == 1500.0  # 100 * 15
    assert final == 1350.0  # 1500 - 10%
    assert com_desconto is True


def testar_analisar_item_sem_desconto():

    produto_teste = {
        "id": 98,
        "nome": "Teclado Teste",
        "preco": 200.0,
        "estoque": 5,  # <= 10, sem desconto
    }

    nome, bruto, final, com_desconto = analisar_item(produto_teste)

    assert bruto == 1000.0
    assert final == 1000.0
    assert com_desconto is False
