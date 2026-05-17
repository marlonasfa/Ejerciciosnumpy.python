import numpy as np

# Uso explicito de np.max y np.min sobre una matriz definida.
matriz = np.array(
    [
        [3, 7, 2],
        [9, 1, 5],
        [4, 8, 6],
    ]
)

print("Matriz:")
print(matriz)
print("Maximo usando np.max:", np.max(matriz))
print("Minimo usando np.min:", np.min(matriz))
