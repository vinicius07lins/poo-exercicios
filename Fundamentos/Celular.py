class celular: 
    def __init__(self,marca, modelo,bateria):
        self.marca = marca
        self.modelo = modelo
        self.bateria = bateria
        
    def mostrar_bateria(self):
        print(f"""
              Marca: {self.marca}
              Modelo: {self.modelo}
              Bateria: {self.bateria}
              """)
        
    def usar(self,quantidade):
        if quantidade > 0 and quantidade <= self.bateria:
            self.bateria -= quantidade
            print(f"Voce usou {quantidade}% de bateria")
        
        else: 
            print("Quantidade invalida!")
        
    def carregar(self, quantidade):
        if quantidade > 0 and self.bateria + quantidade <= 100: 
            self.bateria += quantidade
            print(f"Voce carregou {quantidade}% de bateria")
        
        else: 
            print("Não é possivel carregar essa quantidade!")
        
