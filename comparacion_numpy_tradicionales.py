import numpy as np
import time

# --- Python tradicional ---
# Crear una lista con un millón de números
lista = list(range(1_000_000))

inicio_python = time.time()
print(f"Tiempo tradicional: {inicio_python}")

# Calcular el doble de cada número (método tradicional)
doble_lista = [x * 2 for x in lista]

# Calcular la suma de todos los números
suma_lista = sum(lista)

fin_python = time.time()

tiempo_python = fin_python - inicio_python


# --- NumPy ---
# Crear un array con un millón de números
array = np.arange(1_000_000)

inicio_numpy = time.time()
print(f"Tiempo con NumPy: {inicio_numpy}")

# Calcular el doble de cada número (método vectorizado)
doble_array = array * 2

# Calcular la suma con NumPy
suma_array = np.sum(array)

fin_numpy = time.time()

tiempo_numpy = fin_numpy - inicio_numpy


# --- Resultados ---
print("RESULTADOS COMPARATIVOS")
print("-------------------------")
print("Suma con listas de Python:", suma_lista)
print("Suma con NumPy:", suma_array)
print()
print("Tiempo usando listas de Python:", tiempo_python, "segundos")
print("Tiempo usando NumPy:", tiempo_numpy, "segundos")
