"""
Ejercicio 1: Las operaciones basicas de una calculadora
"""

def obtener_numero(mensaje):
    """Solicita un numero al usuario con validacin"""
    while True:
        try:
            numero = float(input(mensaje))
            return numero
        except ValueError:
            print("Vuelva a intentar por favor ingrese un número valido.")

def mostra_menu():
    """Muestra el menu de operaciones disponible"""
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. División")
    print("5. Salir")

def realizar_operacion(num1, num2, operacion):
    """Se hace una operacion matematica segun la opcion seleccionada"""
    try:
        if operacion == 1:
            resultado = num1 + num2
            simbolo = "+"
        elif operacion == 2:
            resultado = num1 - num2
            simbolo = "-"
        elif operacion == 3:
            resultado = num1 * num2
            simbolo = "*"
        elif operacion == 4:
            if num2 == 0:
                raise ZeroDivisionError("No se puede dividir entre cero")
            resultado = num1 / num2
            simbolo = "/"
        else:
            raise ValueError("Operación no válida")
        
        print(f"\nResultado: {num1} {simbolo} {num2} = {resultado}")
        return resultado
    
    except ZeroDivisionError as e:
        print(f"Error: {e}")
        return None
    except Exception as e:
        print(f"Error inesperado: {e}")
        return None

def main():
    """funcion principal del programa"""
    print("Bienvenido a la Calculadora!")
    
    while True:
        mostra_menu()
        
        try:
            opcion = int(input("Seleccione una opción (1-5): "))
            
            if opcion == 5:
                print("¡Gracias por usar la calculadora!")
                break
            
            if opcion not in [1, 2, 3, 4]:
                print("Error: Opción no válida. Seleccione entre 1-5.")
                continue
            
            # Preguntamos los numero a ingresaar 
            num1 = obtener_numero("Ingrese el primer número: ")
            num2 = obtener_numero("Ingrese el segundo número: ")
            
            # Realizamos la operacion con los numero y segun la opcion
            realizar_operacion(num1, num2, opcion)
            
            # si se quiere continuar
            continuar = input("\nDesea realizar otra operación? (s/n): ").lower()
            if continuar != 's':
                print("Gracias por usar la calculadora!")
                break
                
        except ValueError:
            print("Por favor ingrese un numero valido para la opcion.")
        except KeyboardInterrupt:
            print("\n\nPrograma interrumpido por el usuario. ¡Hasta luego!")
            break

if __name__ == "__main__":
    main()
