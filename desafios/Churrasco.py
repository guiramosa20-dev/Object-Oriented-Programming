from rich import print
from rich.panel import Panel
class Churrasco:
    consumo_padrao:float = 0.4
    preco_kg:float = 82.4
    def __init__(self, titulo, pessoas):
        self.titulo = titulo
        self.pessoas = pessoas
    
    def calcularQuantidade(self) -> float:
        carne = self.pessoas *self.__class__.consumo_padrao
        return carne
    def calcularCusto(self) -> float:
        custo = self.calcularQuantidade()*self.__class__.preco_kg
        return custo
    def custoIndividual(self) -> float:
        return self.calcularCusto()/self.pessoas
    
    def analisar(self):
        conteudo = f"Analisando [green]{self.titulo}[/] com [blue]{self.pessoas}[/] convidados."
        conteudo += f"\nCada participante comerá {Churrasco.consumo_padrao} Kg e cada Kg custa R${Churrasco.preco_kg:,.2f}"
        conteudo += f"\nRecomendo comprar [red]{self.calcularQuantidade():.3f}[/] Kg de carne"
        conteudo += f"\nO custo total será de [blue]R${self.calcularCusto():,.2f}[/]"
        conteudo += f"\nCada pessoa deve pagar [yellow]R${self.custoIndividual():.2f}[/] para participar"
        painel = Panel(conteudo,title=self.titulo)
        return painel
    
churrasco1 = Churrasco("Churrasco dos Fellas",65)
print(churrasco1.analisar())