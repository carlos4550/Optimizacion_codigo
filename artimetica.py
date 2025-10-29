import random
import time

import numpy as np

class Aritmetica:
    def __init__(self, listaA, listaB):
        self.listaA = listaA
        self.listaB = listaB

    def mostrar_suma(self):
        resultado = [a + b for a, b in zip(self.listaA, self.listaB)]
        return resultado

    def mostrar_suma_numpy(self):
        resultado = np.add(self.listaA, self.listaB)
        return resultado

if __name__ == "__main__":
    listaA = [random.randint(0,100) for _ in range(10_000_00)]
    listaB = [random.randint(0,100) for _ in range(10_000_00)]

    arrayA =  np.array(listaA)
    arrayB = np.array(listaB)

    aritmetica = Aritmetica(listaA, listaB)
    aritmeticaArray = Aritmetica(arrayA, arrayB)

    inicio_listas = time.time()
    resultado1 = aritmetica.mostrar_suma()
    fin_listas = time.time()

    inicio_Numpy = time.time()
    resultado2 = aritmeticaArray.mostrar_suma_numpy()
    fin_Numpy = time.time()

    print(f" Comparacion de Rendimiento ".center(35,"*"))
    print(f"Tiempo con listas: {inicio_listas - fin_listas:.4f} segundos")
    print(f"Tiempo con Numpy: {inicio_Numpy - fin_Numpy:.4f} segundos")

    print(f"Los Resultados son iguales??: {np.array_equal(resultado1,resultado2)}")