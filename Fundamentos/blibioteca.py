class Livro: 
    def __init__(self, titulo, autor, disponibilidade):
        self.titulo = titulo
        self.autor = autor
        self.disponibilidade = disponibilidade
        
        
livro1 = Livro("Harry potter", "J.K.Rowling", "Disponivel")
livro2 = Livro("O pequeno principe", "Antone de Saint-Exupery", "Indisponivel")
livro3 = Livro("Dom casmurro", "Machado De Assis", "Indisponivel")

blibioteca = [livro1, livro2, livro3]

print("===== Livros cadastrados ======")

for livro in blibioteca: 
    print(f"Titulo: {livro.titulo}")
    print(f"Autor: {livro.autor}")
    print(f"Disponibilidade: {livro.disponibilidade}")
    print("--------------------------------")