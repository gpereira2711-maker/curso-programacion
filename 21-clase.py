#CREANDO CLASES Y OBJETOS

class Restaurante:
    def agregar_restaurante(self,nombre): #EL SELF ES LO QUE SE REQUIERE PARA GUARDAR LA INFORMACION
        self.nombre = nombre #ATRIBUTO DE LA CLASE AQUI ES DONDE SE ALMACENA LOS DATOS DEL RESTAURANTE
        print(f"agregar restaurante...{self.nombre}")
    def mostrar_informacion(self):
        print(f"El nombre del restaurante es: {self.nombre}")
        
        
class Carro:
    def agregar_carro(self,marca, modelo,color):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        print(f"agregar carro...{self.marca,self.modelo,self.color}")
        
carro = Carro()
carro.agregar_carro("fiat","palio","azul")
carro2 = Carro()
carro2.agregar_carro("chevrolet","epica","verde")
print(f"La marca de mi carro es: {carro.marca} el modelo: {carro2.modelo} el color: {carro2.color}")

    
#INSTANCIAR LA CLASE 
restaurante = Restaurante()
restaurante.agregar_restaurante("El pollo loco")
restaurante.mostrar_informacion()
    
#PUEDO CERAR DIFERENTES 
    
    
    