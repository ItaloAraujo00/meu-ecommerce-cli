# database.py
from sqlmodel import Session, SQLModel, create_engine

ARQUIVO_BANCO = "ecommerce.db"
URL_CONEXAO = f"sqlite:///{ARQUIVO_BANCO}"

engine = create_engine(URL_CONEXAO, echo=False)


def criar_banco_e_tabelas():
    SQLModel.metadata.create_all(engine)


def obter_sessao():
    return Session(engine)
