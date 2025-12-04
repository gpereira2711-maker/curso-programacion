class Carro:
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.encendido = False
    
    def encender(self):
        self.encendido = True
        print("El carro ha encendido.")
        
    def apagar(self):
        
        self.encendido = False
        print("El carro ha apagado.")
        
    def acelerar(self):
        if self.encendido:
            print("El carro está acelerando.")
        else:
            print("El carro debe estar encendido para acelerar")
            
            
            
class Calculator:
    def __init__(self,num1,num2):
        self.num1 = num1
        self.num2 = num2
        
    def suma(self):
        suma = self.num1+self.num2
        print(f"la suma de los 2 numeros es: {suma}")
        
    def resta(self):
        resta = self.num1-self.num2
        print(f"la resta de los 2 numeros es: {resta}")
        
    def multi(self):
        multi = self.num1*self.num2
        print(f"la multiplicacion de los 2 numeros es: {multi}")
        
    def division(self):
        division = self.num1/self.num2
        print(f"la division de los 2 numeros es: {division}")
    
mi_suma = Calculator(10, 25)
mi_resta = Calculator(100, 10)
mi_multi = Calculator(10, 20)
mi_division = Calculator(500, 250)
mi_suma.suma()
mi_resta.resta()
mi_multi.multi()
mi_division.division()

        
    
            
