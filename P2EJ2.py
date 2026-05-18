# Ejercicio 2

from random import randint

# validacion de números ingresados

flag_limiteinferior = False
while flag_limiteinferior == False:
    try:
        limite_inferior = int(input("Ingrese un número : "))
        if limite_inferior < 0:
            print("Debe ingresar un número entero")
        else:
            flag_limiteinferior = True
    except:
        print("Debe ingresar un número entero")


flag_limitesuperior = False
while flag_limitesuperior == False:
    try:
        limite_superior = int(input("Ahora ingrese un número superior al anterior: "))
        if limite_superior < 0:
            print("Debe ingresar un número entero")
        else:
            if limite_inferior >= limite_superior:
                print("El segundo número debe ser mayor que el primero")
            else:
                print("Rango correcto")
                flag_limitesuperior = True 

    except:
        print("Ingrese un número valido")


# generar numero par

numero = randint(limite_inferior, limite_superior)

if numero % 2 != 0:
    if numero + 1 <= limite_superior:
        numero_final = numero + 1
    else:
        numero_final = numero - 1
else:
    numero_final = numero

# contador de intentos

intentos = 1
adivinacion = False

intento1 = 0
intento2 = 0

while intentos <= 3 and adivinacion == False:
    intento = int(input(f"intento {intentos}: "))
    if intento == numero_final:
        print("FELICITACIONES!! ADIVINASTE :D")
        adivinacion = True
    else:
        if intento < numero_final:
            print("El número es mayor")
        else:
            print("El número es menor")
    if intentos == 1:
        intento1 = intento
    elif intentos == 2:
        intento2 = intento

        distancia_intento1 = abs(numero_final - intento1)
        distancia_intento2 = abs(numero_final - intento2)

        print("Bueno, te daré una pista....")
        if distancia_intento1 < distancia_intento2:
            print(f"El número esta mas cerca de {intento1} que de {intento2} ")
        elif distancia_intento2 < distancia_intento1:
            print(f"El numero esta mas cera de {intento2} que de {intento1}")
        else:
            print("Estuviste igual de cerca en ambos intentos")

    intentos += 1

if adivinacion == False:
    print("Perdiste :( ")
    print(f"El número era {numero_final}")