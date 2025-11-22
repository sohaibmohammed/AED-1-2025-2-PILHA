from Autor import Autor

# O Livro agora é o nó da pilha
class Livro:

  def __init__(self, titulo: str, autor: Autor):
    self.titulo = titulo
    self.autor = autor
    self.proximo = None 
    
  def __str__(self):
    return f"{self.titulo} - Autor: {self.autor.nome}"
