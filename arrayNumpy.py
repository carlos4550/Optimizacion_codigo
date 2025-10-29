import numpy as np

# Crear un array de NumPy
numeros = np.array([1, 2, 3, 4, 5])

# Calcular la suma, media y desviación estándar
suma = np.sum(numeros)
media = np.mean(numeros)
desviacion = np.std(numeros)

print("Array:", numeros)
print("Suma:", suma)
print("Media:", media)
print("Desviación estándar:", desviacion)

# Operaciones elemento a elemento
doble = numeros * 2
cuadrado = numeros ** 2

print("Doble de cada número:", doble)
print("Cuadrado de cada número:", cuadrado)
