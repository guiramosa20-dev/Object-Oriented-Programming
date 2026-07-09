class Funcionario:
    def __init__(self,nome,setor,cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentar(self):
        print(f"Olá, meu nome é {self.nome}, trabalho no setor de {self.setor} e meu cargo é {self.cargo}.\f")

f1 = Funcionario("João","TI","Engenheiro de Hardware")
f2 = Funcionario("Maria","Portaria","Guarda")

f1.apresentar()
f2.apresentar()