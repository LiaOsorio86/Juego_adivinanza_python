import random


numero_secreto= random.randint(0,100)
cantidad_intentos=0
suma_intentos=int(7)
no_adivinado= True

print ('Bienvenido al juego de adivinar el numero secreto!')

while no_adivinado:
    if not cantidad_intentos < suma_intentos:
        print ('Llegaste al maximo de intentos. El numero era ', numero_secreto)
        break

    numero= int(input('Ingrese un numero del 1 al 99: '))

    if numero==numero_secreto:
        print ('Adivinaste! El numero era ', numero_secreto)
        no_adivinado=False
    elif numero>numero_secreto:
        print ('El numero secreto es menor')
    else:
        print ('El numero secreto es mayor')

    cantidad_intentos +=1