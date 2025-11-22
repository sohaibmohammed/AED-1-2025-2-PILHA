from NoAutor import NoAutor
from Autor import Autor

class ListaAutores:
  def __init__(self):
    self.primeiro = None
    self.tamanho = 0
  
  def esta_vazia(self):
    return self.tamanho == 0

  def adicionar_autor(self, autor: Autor):
    novo_no = NoAutor(autor)

    if self.esta_vazia():
      self.primeiro = novo_no
      self.tamanho += 1
      print(f"Autor '{autor.nome}' adicionado (Primeiro).")
      return

    anterior = None
    atual = self.primeiro

    # Percorre a lista até achar a posição correta (onde o nome do novo autor é menor que o atual)
    while atual is not None:
      if autor.nome.lower() < atual.autor.nome.lower():
        break
      anterior = atual
      atual = atual.proximo

    # QUado o novo autor é o primeiro 
    if anterior is None:
      novo_no.proximo = self.primeiro
      self.primeiro = novo_no
    # Quando vamos inserir no meio ou no final
    else:
      novo_no.proximo = atual
      anterior.proximo = novo_no
  
    self.tamanho += 1
    print(f"Autor '{autor.nome}' adicionado e ordenado.")

  def imprimir(self):
    if self.esta_vazia():
      print("\nLista de Autores Vazia.")
      return

    print("\n********* Lista de Autores")
    atual = self.primeiro
    while atual:
      print(f"Nome: {atual.autor.nome}")
      atual = atual.proximo