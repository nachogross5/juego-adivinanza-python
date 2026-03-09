from operator import truediv
import random

numero_secreto = random.randint(1,100)
adivinado = False
cant_intentos = 0
cant_max_intentos = 5

print('bienvenido al juego de adivinar el numero secreto')
while not adivinado and cant_intentos < cant_max_intentos:
    entrada = input('introduce un numero del 1 al 99: ')
    numero= int(entrada)

    if numero == numero_secreto:
        print('felicitaciones, has adivinado el numero')
        adivinado = True
    elif numero < numero_secreto:
        print('el numero secreto es mayor al numero ingresado')   
    else:
        print('el numero secreto es menor al numero ingresado')

    cant_intentos += 1

    if not cant_intentos < cant_max_intentos:
        print('GAME OVER')



