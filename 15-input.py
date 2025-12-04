nombre = input('Cual es tu nombre?\r\n') #retorno del carrete \n salto de linea

print(f'tu nombre es {nombre}')

edad = input('Cual es tu edad?\r\n')
#convertir edad en un entero
edad = int(edad) #float #str

if edad >=18:
    print(f'eres mayor de edad y puedes votar')
else:
    print(f'lo sentimos aun eres un pelaito')
    
#caso que un usuario ingrese otro valor que no sea numero
edad = input('Cual es tu edad?')
try:
    edad = int(edad)
    if edad >= 18:
        print(f'Eres mayor de edad y puedes votar')
    else:
        print(f'Aun no tienes la edad para votar.')
except ValueError:
    print("Por favor, ingresa un numero valida para la edad.")
