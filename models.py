from sqlmodel import Field, SQLModel


class Produto(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nome: str = Field(index=True)
    preco: float
    estoque: int
