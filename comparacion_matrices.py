# --- Comparación de matrices ---
import numpy as np

# Crear dos matrices 3x3 en Python (listas anidadas)
A_lista = [[1, 2, 3],
           [4, 5, 6],
           [7, 8, 9]]

B_lista = [[9, 8, 7],
           [6, 5, 4],
           [3, 2, 1]]

# Multiplicación de matrices "a mano"
resultado_lista = [[sum(A_lista[i][k] * B_lista[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

# Con NumPy
A_array = np.array(A_lista)
B_array = np.array(B_lista)
resultado_numpy = np.dot(A_array, B_array)

print("\nMultiplicación de matrices tradicional:", resultado_lista)
print("Multiplicación de matrices con NumPy:\n", resultado_numpy)
