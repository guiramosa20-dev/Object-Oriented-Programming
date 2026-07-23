from rich import print
import time

class Livro:
    def __init__(self,titulo,paginas):
        self.titulo = titulo
        self.TotalPaginas = paginas
        self.paginaAtual = 1

        print(f":open_book: [blue]Você acabou de abrir o livro [red]{self.titulo}[/red] que tem {self.TotalPaginas} páginas. Você está na página [yellow]{self.paginaAtual}[/]")
    
    def avancarPaginas(self, qtd=1):
        cont = 0
        for i in range(1,qtd):
            if not self.fim_livro():
                self.paginaAtual += 1
                print(f"Pág{self.paginaAtual} :arrow_forward: ",end='')
                time.sleep(0.5)
                cont += 1
        print(f"[blue]Você avançou [yellow]{cont}[/] páginas. Você agora está na página [yellow]{self.paginaAtual}[/]")
        
        if self.fim_livro():
            print(f":closed_book: [red]Você chegou ao final do livro '{self.titulo}'[/]")

    def fim_livro(self) -> bool:
        return True if self.paginaAtual == self.TotalPaginas else False

l1 = Livro("Por onde fui",20)
l1.avancarPaginas(5)
l1.avancarPaginas(10)
l1.avancarPaginas(50)
l1.avancarPaginas(5)

