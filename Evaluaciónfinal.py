# ==============================================================================
# UNAD - Fundamentos de Programación 
# Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
# Fase 5 - Evaluación Final POA
# Problema 1: Evaluación del Nivel de Compromiso de Clientes
# Lenguaje: Python 3
# ==============================================================================

def evaluar_compromiso(duracion, clics):
    """
    Evalúa y clasifica el nivel de compromiso de una sesión de cliente.
    
    Parámetros:
        duracion (float/int): Duración de la sesión en segundos.
        clics (int): Número de clics realizados durante la sesión.
        
    Retorna:
        str: Categoría de compromiso ("Alto", "Bajo" o "Medio").
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def imprimir_encabezado():
    """Muestra el encabezado del informe en consola."""
    print("\n" + "=" * 65)
    print("        INFORME DE EVALUACIÓN - NIVEL DE COMPROMISO DE CLIENTES")
    print("=" * 65)


def procesar_sesiones(matriz_sesiones):
    """
    Recorre la matriz de datos e imprime el informe tabulado en consola.
    
    Parámetros:
        matriz_sesiones (list): Lista de listas con formato [ID, Duración, Clics].
    """
    imprimir_encabezado()
    print(f"{'ID CLIENTE':<15} | {'DURACIÓN (s)':<15} | {'CLICS':<10} | {'COMPROMISO':<12}")
    print("-" * 65)
    
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        nivel = evaluar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} | {duracion:<15} | {clics:<10} | {nivel:<12}")
        
    print("=" * 65 + "\n")


def main():
    """
    Función principal que define la matriz con los registros de prueba
    y ejecuta el procesamiento de las sesiones.
    """
    sesiones = [
        ["CLI-101", 240, 12],
        ["CLI-102", 45, 10],
        ["CLI-103", 120, 5],
        ["CLI-104", 200, 2],
        ["CLI-105", 310, 15],
        ["CLI-106", 90, 4]
    ]
    
    procesar_sesiones(sesiones)


if __name__ == "__main__":
    main()