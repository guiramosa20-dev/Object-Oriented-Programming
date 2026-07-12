from rich import print
class Churrasco:
    def __init__(self, pessoas):
        self.pessoas = pessoas
    
    def calcularQuantidade(self):
        carne = self.pessoas *0.4
        return carne
    def calcularCusto(self):
        custo = self.calcularQuantidade()*82.4
        return custo
    
churrasco1 = Churrasco(3000)
print("[red bold]Informações do churrasco: [/]\n")
print(f"[bold]Carne por pessoa: 400g[/]")
print(f"[bold]Preço da carne: R$82,40/kg[/]\n")
print(f"Quantidade de carne necessária: {churrasco1.calcularQuantidade()}kg")
print(f"Custo total do churrasco: R${churrasco1.calcularCusto():.2f}")