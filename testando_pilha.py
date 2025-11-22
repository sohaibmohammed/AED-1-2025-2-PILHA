from PilhaLivros import PilhaLivros
from ListaAutores import ListaAutores
from Autor import Autor

#Testando lista de autors encadeada
lista_autores = ListaAutores()

# Criando autores
autor1 = Autor(1, "Tanenbaum")
autor2 = Autor(2, "Cormen")
autor3 = Autor(3, "Navathe")
autor4 = Autor(4, "Pressman")

# Adicionando na lista
lista_autores.adicionar_autor(autor1) 
lista_autores.adicionar_autor(autor2) 
lista_autores.adicionar_autor(autor3) 
lista_autores.adicionar_autor(autor4) 

# Autores ordenados
lista_autores.imprimir()

#Pilha de livros
pilha_de_livros = PilhaLivros()
pilha_de_livros.adicionar("Redes de Computadores", autor1)
pilha_de_livros.adicionar("Algoritmos: Teoria e Prática", autor2)
pilha_de_livros.adicionar("Introdução a Sistemas de Banco de Dados", autor3)
pilha_de_livros.adicionar("Engenharia de Software", autor4)

# Imprimindo a pilha completa
pilha_de_livros.imprimir()

# Removendo o topo (Deve ser o Engenharia de Software/Pressman)
pilha_de_livros.remover()

# Removendo mais um (Deve ser Banco de Dados/Navathe)
pilha_de_livros.remover()

# Mostrando o que sobrou na pilha
pilha_de_livros.imprimir()