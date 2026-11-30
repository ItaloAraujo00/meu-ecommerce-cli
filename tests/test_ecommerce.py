import pytest
from sqlmodel import SQLModel, create_engine
from sqlmodel.pool import StaticPool

import services
from calculator import analisar_item
from models import Produto


@pytest.fixture(name="engine_memoria")
def fixture_engine_memoria(monkeypatch):
    engine_teste = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine_teste)
    monkeypatch.setattr(services, "engine", engine_teste)
    return engine_teste


def test_analisar_item_sem_desconto():
    produto = Produto(id=1, nome="Mouse", preco=100.0, estoque=5)
    nome, bruto, final, com_desconto = analisar_item(produto)

    assert nome == "Mouse"
    assert bruto == 500.0
    assert final == 500.0
    assert com_desconto is False


def test_analisar_item_com_desconto():
    produto = Produto(id=2, nome="Monitor", preco=600.0, estoque=2)
    _, bruto, final, com_desconto = analisar_item(produto)

    assert bruto == 1200.0
    assert final == 1080.0
    assert com_desconto is True


def test_cadastrar_e_listar_produto(engine_memoria):
    sucesso, msg = services.cadastrar_produto("Teclado", "250.50", "10")
    assert sucesso is True
    assert "ID 1" in msg

    produtos = services.listar_produtos()
    assert len(produtos) == 1
    assert produtos[0].nome == "Teclado"
    assert produtos[0].preco == 250.50


def test_cadastrar_produto_invalido(engine_memoria):
    sucesso_nome, _ = services.cadastrar_produto("12345", "100", "5")
    sucesso_preco, _ = services.cadastrar_produto("Cadeira", "-50", "5")
    sucesso_estoque, _ = services.cadastrar_produto("Mesa", "200", "-1")

    assert sucesso_nome is False
    assert sucesso_preco is False
    assert sucesso_estoque is False
    assert len(services.listar_produtos()) == 0


def test_atualizar_produto(engine_memoria):
    services.cadastrar_produto("Fone", "150", "4")

    sucesso, _ = services.atualizar_produto(1, "Fone Pro", "200", "8")
    assert sucesso is True

    produtos = services.listar_produtos()
    assert produtos[0].nome == "Fone Pro"
    assert produtos[0].preco == 200.0
    assert produtos[0].estoque == 8


def test_deletar_produto(engine_memoria):
    services.cadastrar_produto("Webcam", "300", "3")

    sucesso, _ = services.deletar_produto(1)
    assert sucesso is True
    assert len(services.listar_produtos()) == 0

    sucesso_inexistente, _ = services.deletar_produto(999)
    assert sucesso_inexistente is False
