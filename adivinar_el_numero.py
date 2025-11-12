import random

print("------------------------------")
print("      ADIVINA EL NUMERO")
print("------------------------------")

# Utilizamos la función randint del módulo random para generar nuestro número secreto
num_secret = random.randint(1, 20)

# Indicamos la cantidad de intentos que tendrá el usuario para adivinar
intentos = 0
max_intentos = 4

print("He pensado un número entre 1 y 20. ¡Intenta adivinarlo!")

# Por medio de un ciclo while le daremos vida al juego
# Si el número de intentos llega al máximo, el juego terminará
while intentos < max_intentos:
    entrada = input("Ingresa tu número: ")

    # Validamos que el valor ingresado sea un número entero
    if entrada.isdigit():
        intento = int(entrada)
        intentos += 1

        # Verificamos si el número ingresado es el secreto
        if intento == num_secret:
            print("¡Felicidades! Adivinaste el número.")
            break
        else:
            # Caso contrario, le mostramos al usuario los intentos restantes
            print(f"Incorrecto. Te quedan {max_intentos - intentos} intentos.")
    else:
        print("Por favor ingresa un número válido.")

# En caso de que el usuario no consiga adivinar, mostramos el número correcto
if intentos == max_intentos and intento != num_secret:
    print(f"Lo siento, el número era {num_secret}.")
