#operadores de comparacion
# == igual a 
# < menor que
# > mayor que
# <= menor o igual que 
# >= mayor o igual que 

a = 5
b = 3
igual = a == b # igual es false
diferente = a != b #difrente true
mayor = a >= b # mayor es true

#CONDICIONAL
ahorro = 0
if ahorro >=50:
    print("Nos vamos de viaje")
else:
    print("no hay plata chamo")
    
    
    
#REVISAMOS SI UN VALOR ES DIFERENTE EN PYTHON STRING
lenguaje = 'c+'
if not lenguaje == 'python':
    print(f'super eres un crack de {lenguaje}')
else:
    print(f'no eres un crack de {lenguaje}')
    

#EVALUACION BOOLEAN
usuario_autenticado = False
if usuario_autenticado:
    print(f'el usuario se autetico con exito')
else:
    print(f'el usuario no se autentico vuelva a intentarlo')
    
usuario_autenticado = True
if usuario_autenticado:
    print(f'el usuario se autentico con exito')
else:
    print(f'el usuario no se autentico vuelva a intentarlo')
    
#CONDICIONALES CON LIST 
superheroes = ['superman','spiderman','mujer maravilla','hercules']
if 'superman' in superheroes:
    print('amas a superman')
else:
    print('tu superheroe no es batman')
    
usuarios = ['superadmin','admin','invitado']
if 'superadmin' in usuarios:
    print('tienes acceso')
else:
    print('no tienes acceso y .')
    
#condicionales anidados 
acceso_usuario = True
acceso_admin = False

if acceso_usuario:
    if acceso_admin:
        print('acceso total')
    else:
        print('El usuario no es admin')
else:
    print('El usuario no esta autenticado')