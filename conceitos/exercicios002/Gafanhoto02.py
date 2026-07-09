class Gafanhoto:
    """Classe de teste que recebe o nome e idade de um Gafanhoto.

    Para instanciá-la, use:
    variável = Gafanhoto(nome,idade)"""
    def __init__(self,nome="",idade=0):
        self.nome = nome
        self.idade = idade
    def aniversario(self):
        self.idade += 1

    def __str__(self): #overriding do método str
        return f"{self.nome} é gafanhoto(a) e tem {self.idade} anos de idade.\n"
    
#instanciações
g1 = Gafanhoto("Guilherme",19)
g1.aniversario()
g2 = Gafanhoto("Ami",15)
print(g1)
print(g2)
print(g1.__dict__)#mostra o estado do objeto g1. Mas não é possível fazer overring dele
print(g2.__getstate__())#faz a mesma coisa que o __dict__, mas é possível fazer overriding dele

g3 = Gafanhoto("Jimmy",12)
print(g3.__class__)#mostra a classe que o objeto g3 pertence.
