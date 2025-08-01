import random

def jugar_adivinanza():
    print("Adivina el numero")
    print("dificultad:")
    print("1. Facil (1-50)")
    print("2. Medio (1-100)")
    print("3. Dificil (1-200)")

    opcion = input("Elige una opción 1-3: ")
    if opcion == "1":
        rango_max = 50
    elif opcion == "2":
        rango_max = 100
    elif opcion == "3":
        rango_max = 200
    else:
        print("Opción no válida. Se usar el nivel Medio por defecto.")
        rango_max = 100

    secret = random.randint(1, rango_max)
    intentos_maximos = 7
    intentos = 0

    print(f"\nAdivina el número entre 1 y {rango_max}. Tienes {intentos_maximos} intentos.")

    while intentos < intentos_maximos:
        try:
            intento = int(input(f"Intento {intentos + 1}: "))
        except ValueError:
            print("Debes ingresar un número valido.")
            continue

        intentos += 1

        if intento == secret:
            print(f"Correcto! Adivinaste el número en {intentos} intentos.")
            break
        elif intento < secret:
            print("El numero secreto es mayor.")
        else:
            print("El número secreto es menor.")
    else:
        print(f"Se terminaron los intentos. El número era: {secret}")

if __name__ == "__main__":
    jugar_adivinanza()
