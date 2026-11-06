import json

ARQUIVO_DADOS = "produtos.json"


def carregar_produtos() -> list[dict]:

    try:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []


def salvar_produtos(catalogo: list[dict]):
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
        json.dump(catalogo, arquivo, ensure_ascii=False, indent=4)
