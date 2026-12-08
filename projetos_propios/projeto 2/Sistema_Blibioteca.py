class Livro: 
    def __init__(self, titulo, autor, disponivel):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = disponivel
        
    def mostrar_informacoes(self):
        print("---------------")
        print(f"Nome do livro: {self.titulo}")
        print(f"Autor: {self.autor}")
        
        if self.disponivel:
            print("Disponibilidade: Disponivel")
            
        else: 
            print("Disponibilidade: Emprestado")
            
    def emprestar(self): 
        if self.disponivel: 
            self.disponivel = False
            print("Livro emprestado com sucesso!")
        
        else: 
            print("Este livro já esta emprestado!")
            
    def devolver(self):
        if not self.disponivel: 
            self.disponivel = True
            print("Livro devolvido com sucessso!")
        
        else: 
            print("Este livro já está disponivel!")
            

class Usuario: 
    def __init__(self, nome, idade, matricula):
        self.nome = nome 
        self.idade = idade
        self.matricula = matricula
        
    def mostrar_usuario(self):
        print("--- DADOS DO USUARIO ---")
        print(f"Nome : {self.nome}")
        print(f"idade : {self.idade}")
        print(f"Matricula : {self.matricula}")
        
class Blibioteca: 
    def __init__(self):
        self.livros = []
        self.usuarios = []
        
    def adcionar_livro(self, livro): 
        self.livros.append(livro)
        print("Livro cadastrado com Sucesso")


    def adcionar_usuario(self, usuario):
        self.usuarios.append(usuario)
        print("Usuario Cadastrado com Sucesso!")
    