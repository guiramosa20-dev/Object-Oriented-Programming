from rich import print
from rich import inspect

class Funcionario:
    #atributos de classe
    empresa = "ACME Corporation"
    def __init__(self,nome,setor,cargo):
        #atributos de instância
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentar(self) -> str:
        return f"Olá, meu nome é [blue]{self.nome}[/], trabalho no setor de [green]{self.setor}[/] e meu cargo é [red]{self.cargo}[/] da empresa [red]{self.__class__.empresa}[/].\f"

f1 = Funcionario("João","TI","Engenheiro de Hardware")
f2 = Funcionario("Maria","Portaria","Guarda")

print(f1.apresentar())
print(f2.apresentar())

#print(f1.__dict__)
#print(f1)
#setar method e dunder para True
inspect(f1, methods=True)
inspect(Funcionario, all=True)