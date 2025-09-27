class Carro:
    def __init__(self, tipo_carro):
        self.tipo = tipo_carro
        
    def tipo_carro(self):
        return f"{self.tipo} É um carro"
    
class CarroEsportivo(Carro):
    def __init__(self, tipo_carro):
        self.tipo = tipo_carro
        
    def tipo_carro(self):
        return f"{self.tipo} É um carro esportivo"
    
class CarroFamilia(Carro):
    def __init__(self, tipo_carro):
        self.tipo = tipo_carro
        
    def tipo_carro(self):
        return f"{self.tipo} É um carro de familia"
    
class CarroSUV(Carro):
    def __init__(self, tipo_carro):
        self.tipo = tipo_carro
    
    def tipo_carro(self):
        return f"{self.tipo} É um carro SUV"
    
carro = Carro("BYD")
carro_esportivo = CarroEsportivo("Bugatti Chirom")
carro_familia = CarroFamilia("Chevrolet Spin")
carro_SUV = CarroSUV("toyota")

print(carro.tipo_carro())
print(carro_esportivo.tipo_carro())
print(carro_familia.tipo_carro())
print(carro_SUV.tipo_carro())
        
    
    
    
        
       
        