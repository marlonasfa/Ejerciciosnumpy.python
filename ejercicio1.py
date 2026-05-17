import numpy as np

# Obtener maximo y minimo de una matriz aleatoria de 4x4.
matriz = np.random.randint(1, 101, size=(4, 4))

print("Matriz:")
print(matriz)
print("Maximo:", np.max(matriz))
print("Minimo:", np.min(matriz))
