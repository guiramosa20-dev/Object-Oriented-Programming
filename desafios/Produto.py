from rich import print
from rich.panel import Panel

class Produto:
    def __init__(self,nome,preco):
        self.nome = nome
        self.preco = preco

    def __str__(self):
        return f"{self.nome} custa R${self.preco:,.2f}"
    

    def gerarEtiqueta(self):
        conteudo = f"{self.nome.center(30,' ')}"
        conteudo += f"{'-'*30}"
        precof = f"R${self.preco:,.2f}"
        conteudo += f"{precof.center(30, '.')}"
        etiqueta = Panel(conteudo, title="Produto",width=34)
        return etiqueta
#instanciação de objeto

produto1 = Produto("Lápis",2.13)
produto2 = Produto("Borracha",10.00)
produto3 = Produto("Papel A4 (resma)",40.50)

print(produto1.gerarEtiqueta())
print(produto2.gerarEtiqueta())
print(produto3.gerarEtiqueta())