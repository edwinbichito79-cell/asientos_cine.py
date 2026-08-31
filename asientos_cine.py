# ==============================================================================
# Programa: Gestión de Reserva de Asientos de Cine
# Unidad 3: Arreglos N-Dimensionales (Matrices)
# Objetivo: Demostrar la creación, modificación e iteración mediante bucles anidados
# ==============================================================================

# 1. Crear matriz de 3 filas x 4 columnas inicializada en 0 (asientos libres)
# 0 = Libre, 1 = Reservado (0 = libre)
asientos = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]
print("--- SISTEMA DE RESERVA DE CINE ---")
print("Filas válidas: 0, 1, 2")
print("Columnas válidas: 0, 1, 2, 3\n")

# 2. Solicitar al usuario la posición que desea reservar
try:
        fila = int(input("Ingrese el número de fila (0-2): "))
        columna = int(input("Ingrese el número de columna (0-3): "))

# Validación básica de índices dentro del rango de la matriz
        if 0 <= fila < 3 and 0 <= columna < 4:
 # 3. Marcar el asiento seleccionado como reservado (1)
            asientos[fila][columna] = 1
            print(f"\n¡Reserva exitosa en la Fila {fila}, Columna {columna}!\n")
        else:
            print("\nError: Fila o columna fuera de rango. Se mostrará el estado inicial.\n")

except ValueError:
        print("\nError: Debe ingresar números enteros válidos.\n")

    # 4. Recorrido de la matriz mediante bucles anidados para mostrar la tabla
print("Estado actual de la sala de cine:")
    
    # Bucle externo: recorre cada fila de la matriz
for i in range(len(asientos)):
        # Bucle interno: recorre cada columna de la fila actual
        for j in range(len(asientos[i])):
            # end=" " evita el salto de línea para imprimir los asientos de la fila juntos
            print(asientos[i][j], end=" ")
        
        # Salto de línea al terminar de imprimir todos los elementos de una fila
        print()

