"""
Ejercicio 1: Operaciones Matemáticas Básicas
Calculadora que realiza operaciones básicas con validación de datos
"""

def obtener_numero(mensaje):
    """Solicita un número al usuario con validación"""
    while True:
        try:
            numero = float(input(mensaje))
            return numero
        except ValueError:
            print("Error: Por favor ingrese un número válido.")

def mostrar_menu():
    """Muestra el menú de operaciones disponibles"""
    print("\n=== CALCULADORA ===")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")
    print("==================")

def realizar_operacion(num1, num2, operacion):
    """Realiza la operación matemática seleccionada"""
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
    """Función principal del programa"""
    print("¡Bienvenido a la Calculadora!")
    
    while True:
        mostrar_menu()
        
        try:
            opcion = int(input("Seleccione una opción (1-5): "))
            
            if opcion == 5:
                print("¡Gracias por usar la calculadora!")
                break
            
            if opcion not in [1, 2, 3, 4]:
                print("Error: Opción no válida. Seleccione entre 1-5.")
                continue
            
            # Solicitar números
            num1 = obtener_numero("Ingrese el primer número: ")
            num2 = obtener_numero("Ingrese el segundo número: ")
            
            # Realizar operación
            realizar_operacion(num1, num2, opcion)
            
            # Preguntar si desea continuar
            continuar = input("\n¿Desea realizar otra operación? (s/n): ").lower()
            if continuar != 's':
                print("¡Gracias por usar la calculadora!")
                break
                
        except ValueError:
            print("Error: Por favor ingrese un número válido para la opción.")
        except KeyboardInterrupt:
            print("\n\nPrograma interrumpido por el usuario. ¡Hasta luego!")
            break

if __name__ == "__main__":
    main()
