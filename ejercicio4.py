import numpy as np

# np.eye crea una matriz cuadrada con 1 en la diagonal principal
# y 0 en el resto de posiciones.
matriz = np.eye(5, dtype=int)

print("Resultado de np.eye(5):")
print(matriz)
print("La diagonal principal contiene 1 y las demas posiciones contienen 0.")
