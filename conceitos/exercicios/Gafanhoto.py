#Declaração de classe
class Gafanhoto:
    def __init__(self):
        self.nome = ""
        self.idade = 0

    def aniversario(self):
        self.idade = self.idade +1

    def mensagem(self):
        return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade."
    
#declaração de objetos
g1 = Gafanhoto()
g1.nome = "Guilherme"
g1.idade = 19
g1.aniversario()
print(g1.mensagem())

g2 = Gafanhoto()
g2.nome = "Ami"
g2.idade = 15
print(g2.mensagem())