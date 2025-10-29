import numpy as np

matriz_original = np.array([
    [23,45,67],
    [78,35,55],
    [120,150,95]
])

print(f" Matriz Original ".center(25,"*"))
print(matriz_original)

#Suma Total
sum_total = np.sum(matriz_original)

# Calculamos el valor medio
media_filas = np.mean(matriz_original, axis=1)
media_columnas = np.mean(matriz_original, axis=0)

# Calculamos el valor minimo y valor maximo
valor_minimo = np.min(matriz_original)
valor_maximo = np.max(matriz_original)

#Trasponer la matriz
matriz_transpuesta = matriz_original.T

print("*" * 25)
print(f"Analisis de Matriz")
print("*" * 25)
print(f"Suma Total: {sum_total}")
print(f"Valor medio por filas: {media_filas}")
print(f"Valor medio por columnas: {media_columnas}")
print(f"Valor minimo: {valor_minimo}")
print(f"Valor maximo: {valor_maximo}")
print(f"Valor de la matriz transpuesta: {matriz_transpuesta}")