"""
Ejercicio 2: Análisis de Texto
Función que analiza texto y calcula la frecuencia de palabras
"""

import re
import string

def limpiar_texto(texto):
    """
    Normaliza el texto eliminando caracteres especiales y convirtiendo a minúsculas
    """
    # Convertir a minúsculas
    texto = texto.lower()
    
    # Eliminar signos de puntuación
    texto = texto.translate(str.maketrans('', '', string.punctuation))
    
    # Eliminar números y caracteres especiales, mantener solo letras y espacios
    texto = re.sub(r'[^a-záéíóúñü\s]', '', texto)
    
    return texto

def analizar_frecuencia_palabras(texto):
    """
    Analiza un texto y devuelve la frecuencia de cada palabra
    
    Args:
        texto (str): El texto a analizar
    
    Returns:
        dict: Diccionario con las palabras como claves y su frecuencia como valores
    """
    if not texto or not isinstance(texto, str):
        return {}
    
    # Limpiar y normalizar el texto
    texto_limpio = limpiar_texto(texto)
    
    # Dividir en palabras
    palabras = texto_limpio.split()
    
    # Filtrar palabras vacías
    palabras = [palabra for palabra in palabras if palabra.strip()]
    
    # Calcular frecuencias
    frecuencias = {}
    for palabra in palabras:
        if palabra in frecuencias:
            frecuencias[palabra] += 1
        else:
            frecuencias[palabra] = 1
    
    return frecuencias

def mostrar_estadisticas(texto, frecuencias):
    """
    Muestra estadísticas detalladas del análisis de texto
    """
    print(f"\n=== ANÁLISIS DE TEXTO ===")
    print(f"Texto original: '{texto}'")
    print(f"Texto procesado: '{limpiar_texto(texto)}'")
    print(f"Total de palabras únicas: {len(frecuencias)}")
    print(f"Total de palabras: {sum(frecuencias.values())}")
    print(f"\nFrecuencia de palabras:")
    
    # Ordenar por frecuencia (descendente) y luego alfabéticamente
    palabras_ordenadas = sorted(frecuencias.items(), key=lambda x: (-x[1], x[0]))
    
    for palabra, frecuencia in palabras_ordenadas:
        print(f"  '{palabra}': {frecuencia}")

def obtener_palabra_mas_frecuente(frecuencias):
    """
    Obtiene la palabra más frecuente del diccionario
    """
    if not frecuencias:
        return None, 0
    
    palabra_max = max(frecuencias, key=frecuencias.get)
    return palabra_max, frecuencias[palabra_max]

def main():
    """Función principal del programa"""
    print("=== ANALIZADOR DE FRECUENCIA DE PALABRAS ===")
    
    while True:
        # Solicitar texto al usuario
        texto = input("\nIngrese el texto a analizar (o 'salir' para terminar): ")
        
        if texto.lower() == 'salir':
            print("¡Gracias por usar el analizador!")
            break
        
        if not texto.strip():
            print("Error: Por favor ingrese un texto válido.")
            continue
        
        # Analizar el texto
        frecuencias = analizar_frecuencia_palabras(texto)
        
        if not frecuencias:
            print("No se encontraron palabras válidas en el texto.")
            continue
        
        # Mostrar resultados
        mostrar_estadisticas(texto, frecuencias)
        
        # Mostrar palabra más frecuente
        palabra_max, freq_max = obtener_palabra_mas_frecuente(frecuencias)
        if palabra_max:
            print(f"\nPalabra más frecuente: '{palabra_max}' ({freq_max} veces)")
        
        # Mostrar diccionario resultante
        print(f"\nDiccionario resultante: {frecuencias}")

def test_ejemplo():
    """Función de prueba con el ejemplo dado"""
    texto_ejemplo = "Ejemplo de texto. Texto para análisis."
    print("=== PRUEBA CON EJEMPLO ===")
    print(f"Texto de entrada: \"{texto_ejemplo}\"")
    
    resultado = analizar_frecuencia_palabras(texto_ejemplo)
    print(f"Resultado esperado: {{'ejemplo': 1, 'de': 1, 'texto': 2, 'para': 1, 'análisis': 1}}")
    print(f"Resultado obtenido: {resultado}")
    
    # Verificar si coincide con el ejemplo
    esperado = {'ejemplo': 1, 'de': 1, 'texto': 2, 'para': 1, 'análisis': 1}
    if resultado == esperado:
        print("✅ ¡Prueba exitosa!")
    else:
        print("❌ Resultado diferente al esperado")

if __name__ == "__main__":
    # Ejecutar prueba del ejemplo
    test_ejemplo()
    print("\n" + "="*50)
    
    # Ejecutar programa principal
    main()
