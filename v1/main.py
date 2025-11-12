#Importamos la libreria random para asi generar los numeros de forma aleatoria
import random

def elegir_dificultad():
    """
    Por medio de la la siguiente funcion podremos elegir la dificultad que tendra el juego.
    Para ello haremos uso una tupla y un diccionario, por medio de la primera definimos la cantidad de numeros
    disponibles en el juego junto a la cantidad de intentos.
    """
    opciones = {
        "1": (10, 5),   # Fácil
        "2": (20, 4),   # Normal
        "3": (100, 7)   # Difícil
    }

    """
    Utilizamos un ciclo while, para mostrarle al usuario un pequeño en donde el podra elegir 
    la dificultad del juego
    """
    while True:
        #Mostramos el menu
        print("\nElige dificultad:")
        print("1) Fácil (1-10, 5 intentos)")
        print("2) Normal (1-20, 4 intentos)")
        print("3) Difícil (1-100, 7 intentos)")

        #Obtenemos la opcion por medio del input y eliminamos los espacios con ayuda de strip
        choice = input("Tu opción (1/2/3): ").strip()

        #Verificamos que la opcion se encuentre registrada en el diccionario que creamos de opciones
        if choice in opciones:
            return opciones[choice]
        
        #En caso de no serlo, enviamos el siguiente mensaje y nos mantenemos en el while
        print("Opción inválida. Intenta de nuevo.")


def pedir_entero(prompt, min_val=None, max_val=None):
    """
    Gracias a la siguiente funcion manejamos la logica a la hora de pedir el numero y validar 
    que este sea valido
        - La variable 'prompt' se encarga de almacenar la cadena de texto que se muestra al pedir el dato
        - 'min_val' y 'max_val' se encargan de definir el rango permitido en el juego
    """
    while True:
        entrada = input(prompt).strip()

        #Por medio de este condicional le permitimos al usuario poder salir del juego
        if entrada.lower() == "q":
            return None

        #Gracias al try-except nos aseguramos de que el dato ingresado por el usuario sea un numero entero
        try:
            valor = int(entrada)
        except ValueError:
            #Con el except le avisamos al usuario que el dato ingresado es invalido
            print("Entrada no válida. Ingresa un número entero o 'q' para salir.")
            continue

        #Se verifica si se especifico el rango
        if (min_val is not None and valor < min_val) or (max_val is not None and valor > max_val):
            print(f"Por favor ingresa un número entre {min_val} y {max_val}.")
            continue

        return valor


def jugar(max_numero, max_intentos):
    """
    Gracias a la funcion 'jugar' podremos generar el numero secreto que debera de adivinar
        - Dependiendo de la eleccion hecha en al principio, 'max_numero' y 'max_intentos' obtendran el numero de las 
        opciones 1, 2 y 3.
    """
    
    #Generamos el numero secreto, este se genera desde bajo el rango del 1 hasta la opcion seleccionada
    num_secreto = random.randint(1, max_numero)
    #Definimos el contador de intentos
    intentos = 0

    #Mostramos un mensaje, el cual indica el rango para la adivinanza
    print(f"\nHe pensado un número entre 1 y {max_numero}. "
          f"Tienes {max_intentos} intentos. (escribe 'q' para rendirte)\n")

    #El ciclo while se ejecutara siempre y cuando el contador de intentos se mantenga menor a la cantidad maxima
    while intentos < max_intentos:
        #Le mostramos al usuario su intento
        intento = pedir_entero(
            f"Intento {intentos + 1}/{max_intentos} - Ingresa tu número (1-{max_numero}): ",
            1,
            max_numero
        )

        #En caso de que el usuaro seleccione q, esto indicara que se rindio, terminando el juego
        if intento is None:
            print("Te has rendido. ¡Hasta la próxima!")
            return False, intentos

        #Se suma 1 intento a nuestra variable contadora
        intentos += 1

        #El condicional se ejecutara cuando se acierta con el numero secreto
        if intento == num_secreto:
            print(f"¡Felicidades! Adivinaste el número en {intentos} intento(s). 🎉")
            return True, intentos

        #Si falla se le da una pista al usuario y el juego continua
        pista = "más alto" if intento < num_secreto else "más bajo"
        print(f"Incorrecto — intenta un número {pista}. "
              f"Te quedan {max_intentos - intentos} intentos.")

    #Se muestra el siguiente mensaje en caso de que el usuario no adivine el numero
    print(f"\nLo siento, te quedaste sin intentos. El número era {num_secreto}.")
    return False, intentos


def main():
    """
    Función principal del programa.
    Muestra el menú de inicio, ejecuta las partidas y permite repetir el juego.
    """
    print("------------------------------")
    print("      ADIVINA EL NÚMERO")
    print("------------------------------")

    while True:
        #Llamamos a nuetsra funcion para elegir la dificultad
        max_numero, max_intentos = elegir_dificultad()

        #Ejecutamos el juego
        jugar(max_numero, max_intentos)

        #Preguntamos si desea volver a jugar
        again = input("\n¿Quieres jugar de nuevo? (s/n): ").strip().lower()
        if again not in ("s", "si", "y", "yes"):
            print("Gracias por jugar. ¡Hasta luego!")
            break


#Si se ejecuta como script, llamamos a main
if __name__ == "__main__":
    main()