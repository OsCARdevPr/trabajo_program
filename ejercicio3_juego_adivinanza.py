"""
Ejercicio 3: Sistema de Adivinación Numérica
Juego interactivo de adivinanzas numéricas con retroalimentación
"""

import random
import math

class JuegoAdivinanza:
    def __init__(self, rango_min=1, rango_max=100):
        """
        Inicializa el juego con un rango específico
        
        Args:
            rango_min (int): Valor mínimo del rango
            rango_max (int): Valor máximo del rango
        """
        self.rango_min = rango_min
        self.rango_max = rango_max
        self.numero_secreto = None
        self.intentos_maximos = None
        self.intentos_realizados = 0
        self.historial_intentos = []
        
    def calcular_intentos_maximos(self):
        """
        Calcula dinámicamente el número máximo de intentos basado en el rango
        Usa logaritmo base 2 para un balance justo
        """
        rango_total = self.rango_max - self.rango_min + 1
        intentos = max(1, int(math.log2(rango_total)) + 2)
        return intentos
    
    def iniciar_nueva_partida(self):
        """Inicia una nueva partida del juego"""
        self.numero_secreto = random.randint(self.rango_min, self.rango_max)
        self.intentos_maximos = self.calcular_intentos_maximos()
        self.intentos_realizados = 0
        self.historial_intentos = []
        
        print(f"\n🎮 ¡NUEVA PARTIDA INICIADA! 🎮")
        print(f"Adivina el número entre {self.rango_min} y {self.rango_max}")
        print(f"Tienes {self.intentos_maximos} intentos máximo")
        print("=" * 40)
    
    def obtener_numero_usuario(self):
        """
        Solicita y valida la entrada del usuario
        
        Returns:
            int: El número ingresado por el usuario, o None si es inválido
        """
        while True:
            try:
                entrada = input(f"\nIntento {self.intentos_realizados + 1}/{self.intentos_maximos} - Ingresa tu número: ")
                numero = int(entrada)
                
                if numero < self.rango_min or numero > self.rango_max:
                    print(f"❌ El número debe estar entre {self.rango_min} y {self.rango_max}")
                    continue
                
                return numero
                
            except ValueError:
                print("❌ Por favor ingresa un número válido")
            except KeyboardInterrupt:
                print("\n\n🚪 Juego interrumpido por el usuario")
                return None
    
    def procesar_intento(self, numero_usuario):
        """
        Procesa un intento del usuario y proporciona retroalimentación
        
        Args:
            numero_usuario (int): El número que adivinó el usuario
            
        Returns:
            bool: True si adivinó correctamente, False en caso contrario
        """
        self.intentos_realizados += 1
        self.historial_intentos.append(numero_usuario)
        
        if numero_usuario == self.numero_secreto:
            print(f"🎉 ¡FELICITACIONES! Adivinaste el número {self.numero_secreto}")
            print(f"Lo lograste en {self.intentos_realizados} intento(s)")
            self.mostrar_estadisticas()
            return True
        
        elif numero_usuario < self.numero_secreto:
            print(f"📈 El número secreto es MAYOR que {numero_usuario}")
        else:
            print(f"📉 El número secreto es MENOR que {numero_usuario}")
        
        intentos_restantes = self.intentos_maximos - self.intentos_realizados
        if intentos_restantes > 0:
            print(f"💡 Te quedan {intentos_restantes} intento(s)")
            self.mostrar_pista()
        
        return False
    
    def mostrar_pista(self):
        """Muestra una pista basada en los intentos anteriores"""
        if len(self.historial_intentos) >= 2:
            ultimo_intento = self.historial_intentos[-1]
            diferencia = abs(self.numero_secreto - ultimo_intento)
            
            if diferencia <= 5:
                print("🔥 ¡Estás muy cerca!")
            elif diferencia <= 15:
                print("🌡️ Te estás acercando")
            else:
                print("🧊 Aún estás lejos")
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas de la partida terminada"""
        print(f"\n📊 ESTADÍSTICAS DE LA PARTIDA:")
        print(f"   • Número secreto: {self.numero_secreto}")
        print(f"   • Intentos realizados: {self.intentos_realizados}/{self.intentos_maximos}")
        print(f"   • Historial: {self.historial_intentos}")
        
        if self.intentos_realizados == 1:
            print("   🏆 ¡Increíble! Lo adivinaste al primer intento")
        elif self.intentos_realizados <= self.intentos_maximos // 2:
            print("   🌟 ¡Excelente! Muy buen rendimiento")
        else:
            print("   👍 ¡Bien hecho!")
    
    def jugar_partida(self):
        """Ejecuta una partida completa del juego"""
        self.iniciar_nueva_partida()
        
        while self.intentos_realizados < self.intentos_maximos:
            numero_usuario = self.obtener_numero_usuario()
            
            if numero_usuario is None:  # Usuario interrumpió el juego
                return False
            
            if self.procesar_intento(numero_usuario):
                return True  # Adivinó correctamente
        
        # Se agotaron los intentos
        print(f"\n💔 ¡Se agotaron los intentos!")
        print(f"El número secreto era: {self.numero_secreto}")
        self.mostrar_estadisticas()
        return False
    
    def configurar_dificultad(self):
        """Permite al usuario configurar la dificultad del juego"""
        print("\n⚙️ CONFIGURACIÓN DE DIFICULTAD")
        print("1. Fácil (1-50)")
        print("2. Medio (1-100)")
        print("3. Difícil (1-200)")
        print("4. Personalizado")
        
        while True:
            try:
                opcion = int(input("Selecciona la dificultad (1-4): "))
                
                if opcion == 1:
                    self.rango_min, self.rango_max = 1, 50
                elif opcion == 2:
                    self.rango_min, self.rango_max = 1, 100
                elif opcion == 3:
                    self.rango_min, self.rango_max = 1, 200
                elif opcion == 4:
                    self.rango_min = int(input("Número mínimo: "))
                    self.rango_max = int(input("Número máximo: "))
                    
                    if self.rango_min >= self.rango_max:
                        print("❌ El número máximo debe ser mayor que el mínimo")
                        continue
                else:
                    print("❌ Opción no válida")
                    continue
                
                print(f"✅ Dificultad configurada: {self.rango_min} a {self.rango_max}")
                break
                
            except ValueError:
                print("❌ Por favor ingresa un número válido")

def main():
    """Función principal del programa"""
    print("🎯 ¡BIENVENIDO AL JUEGO DE ADIVINANZAS! 🎯")
    print("¿Podrás adivinar el número secreto?")
    
    juego = JuegoAdivinanza()
    
    while True:
        print("\n" + "="*50)
        print("🎮 MENÚ PRINCIPAL")
        print("1. Jugar partida")
        print("2. Configurar dificultad")
        print("3. Ver reglas")
        print("4. Salir")
        print("="*50)
        
        try:
            opcion = input("Selecciona una opción (1-4): ")
            
            if opcion == "1":
                resultado = juego.jugar_partida()
                
                if resultado is not False:  # No fue interrumpido
                    continuar = input("\n¿Quieres jugar otra partida? (s/n): ").lower()
                    if continuar != 's':
                        break
            
            elif opcion == "2":
                juego.configurar_dificultad()
            
            elif opcion == "3":
                mostrar_reglas()
            
            elif opcion == "4":
                print("👋 ¡Gracias por jugar! ¡Hasta la próxima!")
                break
            
            else:
                print("❌ Opción no válida. Selecciona entre 1-4")
                
        except KeyboardInterrupt:
            print("\n\n👋 ¡Gracias por jugar! ¡Hasta la próxima!")
            break

def mostrar_reglas():
    """Muestra las reglas del juego"""
    print("\n📋 REGLAS DEL JUEGO:")
    print("• El sistema genera un número aleatorio en el rango seleccionado")
    print("• Tienes un número limitado de intentos para adivinarlo")
    print("• Después de cada intento recibirás una pista:")
    print("  - 'MAYOR': el número secreto es más grande")
    print("  - 'MENOR': el número secreto es más pequeño")
    print("• El juego termina cuando adivines o se acaben los intentos")
    print("• Los intentos máximos se calculan automáticamente según el rango")

if __name__ == "__main__":
    main()
