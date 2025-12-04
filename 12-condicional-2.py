#CONDICIONAL EL IF ELSE
tipo = 'estudiante'
if tipo=='estudiante':
    print('Tienes un descuento del 50%')
elif tipo=='profesor':
    print('tienes un decuento del 80%')
elif tipo=='invitado':
    print('tienes un descuento del 10%')
else:
    print('NO HOY DESCUENTO')
    

usuario = 'ronald'
tipoUsuario = 'admin'
tiposUsuarios = ['admin','superadmin','usuario']

if tipoUsuario in tiposUsuarios and usuario == 'ronald':
    if tipoUsuario=='superadmin':
        print('acceso total')
    elif tipoUsuario=='admin':
        print('el usuario es admin')
    else:
        print('el usuario es invitado')
else:
    print('el usuario no puede entrar al sistema')