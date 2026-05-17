import numpy as np

# Crear una matriz 6x6 con bordes en 1 y centro en 0.
matriz = np.zeros((6, 6), dtype=int)

matriz[0, :] = 1
matriz[-1, :] = 1
matriz[:, 0] = 1
matriz[:, -1] = 1

print("Matriz con bordes en 1:")
print(matriz)
