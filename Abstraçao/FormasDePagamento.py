from abc import ABC,abstractmethod
from rich import inspect, print

class FormadePagamento(ABC): 
    @abstractmethod
    def processar_pagamento(self, valor: float): 
        pass
    
class PagamentoCeredito(FormadePagamento): 
    def processar_pagamento(self, valor: float):
        total = valor *1.5
        print(f"[green]Pagamento de R$ {total:2f} foi sucessiva![/green]")
        
class Boleto(FormadePagamento): 
    def processar_pagamento(self, valor: float, ):
        print(f"[blue]seu boleto de {valor:2f} foi gerado com sucesso![/blue]")
    
class Pix(FormadePagamento): 
    def processar_pagamento(self, valor : float):
        print(f"[red]QR code gerado com valor de {valor:.2f} foi gerado![/red]")
"""      
teste
pagamentos = [PagamentoCeredito(), Boleto(), Pix()]
for metodo in pagamentos: 
    metodo.processar_pagamento()
"""