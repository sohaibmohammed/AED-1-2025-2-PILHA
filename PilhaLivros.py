from Livro import Livro
from Autor import Autor

# Pilha de Livros (LIFO)
class PilhaLivros:
    def __init__(self):
        self.topo = None
        self.tamanho = 0
    
    #Verifca se está vazia
    def esta_vazia(self):
        return self.tamanho == 0

    #Adiciona o livro sempre no topo
    def adicionar(self, titulo: str, autor: Autor):
        no = Livro(titulo, autor) 
        if self.esta_vazia():
            self.topo = no
        else:
            no.proximo = self.topo
            self.topo = no
        self.tamanho += 1
        print(f"Livro '{titulo}' adicionado.")

    #Remove quando tem elementos
    def remover(self):
        if self.esta_vazia():
            print("Pilha vazia, não tem como remover.")
            return None
        
        livro_removido = self.topo
        self.topo = self.topo.proximo
        self.tamanho -= 1
        
        if self.tamanho == 0:
            self.topo = None
        
        print(f"\nLivro '{livro_removido.titulo}' removido") 
        return livro_removido 

    #Mostra os valores da pilha
    def imprimir(self):
        if self.esta_vazia():
            print("\nPilha vazia!")
            return

        print("\n*********Topo")
        aux = self.topo
        contador = 1
        
        while aux:
            print(f"[{contador}] Livro: {str(aux)}")
            aux = aux.proximo
            contador += 1
        print("*********Base")