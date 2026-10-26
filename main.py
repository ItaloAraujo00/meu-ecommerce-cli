from calculator import analisar_item
from data import produtos_catalogo

def gerar_relatorio_geral(catalogo: list[dict]):
    
    for produto in catalogo:
        nome, bruto, final, com_desconto = analisar_item(produto)

        print(f"Produto: {nome}")
        print(f" - valor bruto em estoque: R$ {bruto:.2f}")

        if com_desconto:
            print(f" - valor com desconto (10%): R% {final:.2f}")
        else:
            print(f"- valor final (sem desconto): R$ {final:.2f}")
        print("-" * 55)

if __name__ == "__main__":
    gerar_relatorio_geral(produtos_catalogo)
