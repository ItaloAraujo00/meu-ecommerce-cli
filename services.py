from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session, select

from database import engine
from models import Produto


def _validar_dados_produto(
    nome: str, preco_str: str, estoque_str: str
) -> tuple[bool, str, tuple[str, float, int] | None]:
    nome_limpo = nome.strip()
    if not nome_limpo or nome_limpo.isdigit():
        return (
            False,
            "Nome invalido. O produto precisa de um nome textual.",
            None,
        )

    try:
        preco = float(preco_str.replace(",", ".").strip())
        estoque = int(estoque_str.strip())
    except ValueError:
        return (
            False,
            "Preco ou estoque invalidos. Digite apenas numeros.",
            None,
        )

    if preco <= 0:
        return False, "O preco deve ser maior que zero.", None

    if estoque < 0:
        return False, "O estoque nao pode ser negativo.", None

    return True, "", (nome_limpo, preco, estoque)


def listar_produtos() -> list[Produto]:
    with Session(engine) as session:
        comando = select(Produto)
        return list(session.exec(comando).all())


def cadastrar_produto(
    nome: str, preco_str: str, estoque_str: str
) -> tuple[bool, str]:
    valido, msg_erro, dados = _validar_dados_produto(
        nome, preco_str, estoque_str
    )
    if not valido or dados is None:
        return False, msg_erro

    nome_limpo, preco, estoque = dados

    with Session(engine) as session:
        try:
            novo_produto = Produto(
                nome=nome_limpo, preco=preco, estoque=estoque
            )
            session.add(novo_produto)
            session.commit()
            session.refresh(novo_produto)
            return (
                True,
                f"Produto '{novo_produto.nome}' cadastrado com ID {novo_produto.id}.",
            )
        except SQLAlchemyError as erro:
            session.rollback()
            return False, f"Erro ao salvar no banco de dados: {erro}"


def atualizar_produto(
    id_produto: int, novo_nome: str, novo_preco_str: str, novo_estoque_str: str
) -> tuple[bool, str]:
    valido, msg_erro, dados = _validar_dados_produto(
        novo_nome, novo_preco_str, novo_estoque_str
    )
    if not valido or dados is None:
        return False, msg_erro

    nome_limpo, preco, estoque = dados

    with Session(engine) as session:
        produto = session.get(Produto, id_produto)
        if not produto:
            return False, f"Produto com ID {id_produto} nao encontrado."

        try:
            produto.nome = nome_limpo
            produto.preco = preco
            produto.estoque = estoque

            session.add(produto)
            session.commit()
            session.refresh(produto)
            return (
                True,
                f"Produto ID {id_produto} ('{produto.nome}') atualizado com sucesso.",
            )
        except SQLAlchemyError as erro:
            session.rollback()
            return False, f"Erro ao atualizar no banco de dados: {erro}"


def deletar_produto(id_produto: int) -> tuple[bool, str]:
    with Session(engine) as session:
        produto = session.get(Produto, id_produto)
        if not produto:
            return False, f"Produto com ID {id_produto} nao foi encontrado."

        try:
            nome_deletado = produto.nome
            session.delete(produto)
            session.commit()
            return (
                True,
                f"Produto ID {id_produto} ('{nome_deletado}') deletado com sucesso.",
            )
        except SQLAlchemyError as erro:
            session.rollback()
            return False, f"Erro ao deletar no banco de dados: {erro}"