"""
Ejercicio 2: Análisis de Texto
"""

import re
import string

def limpia_texto(texto):
    """
    Normalizador de texto para analizar la frecuencia de palabras.
    """
    # Convertimos todas las letras a minusculas
    texto = texto.lower()
    
    # quitamos posibles signos de puntuacion
    texto = texto.translate(str.maketrans('', '', string.punctuation))
    
    # Se eliminan numero y los caracteres especiale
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
    
    # Se limpia el texto
    texto_limpio = limpia_texto(texto)

    # se divide por palabrass
    palabras = texto_limpio.split()
    
    # Filtrar palabras vacias
    palabras = [palabra for palabra in palabras if palabra.strip()]
    
    # Calcular concurrencia de palabras
    frecuencia = {}
    for palabra in palabras:
        if palabra in frecuencia:
            frecuencia[palabra] += 1
        else:
            frecuencia[palabra] = 1
    
    return frecuencia

def mostrar_results(texto, frecuencia):
    """
    Muestra estadísticas detalladas del analisis de texto
    """
    print(f"\n=== ANALISIS DE TEXTO ===")
    print(f"Texto original: '{texto}'")
    print(f"Texto procesado: '{limpia_texto(texto)}'")
    print(f"Total de palabras unicas: {len(frecuencia)}")
    print(f"Total de palabras: {sum(frecuencia.values())}")
    print(f"\nFrecuencia de palabras:")
    
    # Ordenar por frecuencia (descendente) y luego alfabéticamente
    palabras_ordenadas = sorted(frecuencia.items(), key=lambda x: (-x[1], x[0]))
    
    for palabra, frecuencia in palabras_ordenadas:
        print(f"  '{palabra}': {frecuencia}")

def obtener_palabra_mas_frecuente(frecuencia):
    """
    Obtiene la palabra mas frecuente del diccionario
    """
    if not frecuencia:
        return None, 0
    
    palabra_max = max(frecuencia, key=frecuencia.get)
    return palabra_max, frecuencia[palabra_max]

def main():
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
        frecuencia = analizar_frecuencia_palabras(texto)
        
        if not frecuencia:
            print("No se encontraron palabras válidas en el texto.")
            continue
        
        # Mostrar resultados de el analisis
        mostrar_results(texto, frecuencia)
        
        # Mostrar palabra más frecuente
        palabra_max, freq_max = obtener_palabra_mas_frecuente(frecuencia)
        if palabra_max:
            print(f"\nPalabra más frecuente: '{palabra_max}' ({freq_max} veces)")
        
        # Mostrar diccionario resultante
        print(f"\nDiccionario resultante: {frecuencia}")


if __name__ == "__main__":
    
    # Ejecutar programa principal
    main()
