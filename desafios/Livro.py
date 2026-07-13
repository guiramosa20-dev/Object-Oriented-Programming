from rich import print

class Livro:
    def __init__(self,paginas):
        self.paginas = paginas
        self.paginasLidas = 1
    
    def passarPagina(self, pular=1):
        
        for i in range(pular):
            if self.paginasLidas <= self.paginas:      
                print(f"Página {self.paginasLidas} :right_arrow:",end="  ")
                self.paginasLidas += 1
            else:
                print("\n[green]Livro finalizado![/green]")

l1 = Livro(10)

while True:
    passar = int(input("\n Quantas páginas leu? (digite 0 para pausar a leitura): ").strip())
    if passar == 0:
        break
    l1.passarPagina(passar)
print("[red bold]Leitura pausada/finalizada! não se esqueça de retomar ou ler outro livro![/]")