from rich import print
from rich.panel import Panel

class Produto:
    def __init__(self,nome,preco):
        self.nome = nome
        self.preco = preco

    def gerarEtiqueta(self):
        return Panel(f"Preço: R${self.preco:.2f}", title=self.getNome(), width=30, height=3,style="green")
    
#instanciação de objeto

produto1 = Produto("Lápis",2.13)
produto2 = Produto("Borracha",10.00)
produto3 = Produto("Papel A4 (resma)",40.50)

print(produto1.gerarEtiqueta())
print(produto2.gerarEtiqueta())
print(produto3.gerarEtiqueta())