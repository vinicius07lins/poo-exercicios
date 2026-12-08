class Calculadora: 
    def __init__(self, numero1, numero2):
        self.numero1 = numero1 
        self.numero2 = numero2
        
    def somar(self): 
        return self.numero1 + self.numero2
    
    def subtrair(self): 
            return self.numero1 - self.numero2

    def multiplicar(self): 
            return self.numero1 * self.numero2
        
    def dividir(self): 
        if self.numero2 == 0: 
            return "Não foi possivel dividir por zero!"
        
    
print("======== Calculadora ==========")

numero1 = float(input("Digite o primeiro numero: "))
numero2 = float(input("Digite o segundo numero : "))

calculadora = Calculadora(numero1, numero2)

print("\nEscolha uma opção: ")
print("1 - somar")
print("2 - Sub")
print("3 - Mult")
print("4 - div")

opcao = input("Digite sua opcao: ")

if opcao == "1": 
    print("Resultado:", calculadora.somar())
    
elif opcao == "2": 
    print("Resultado:", calculadora.subtrair())
    
elif opcao == "3": 
    print("Resultado:", calculadora.multiplicar())
    
elif opcao == "4": 
    print("Resultado:", calculadora.dividir())
    
else : 
    print("Opção invalida!")