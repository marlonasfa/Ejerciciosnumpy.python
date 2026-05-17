import numpy as np


def simular_movimiento_2d(pasos=100, semilla=42):
    """Simula el movimiento aleatorio de una particula en 2D."""
    rng = np.random.default_rng(semilla)
    desplazamientos = rng.integers(-1, 2, size=(pasos, 2))
    trayectoria = np.cumsum(desplazamientos, axis=0)
    return desplazamientos, trayectoria


def crear_tablero_ajedrez():
    """Construye una matriz 8x8 con 0 y 1 alternados."""
    return np.indices((8, 8)).sum(axis=0) % 2


def obtener_unicos_y_frecuencias(array):
    """Devuelve los valores unicos y la frecuencia de cada uno."""
    return np.unique(array, return_counts=True)


def main():
    print("RETO 1: Movimiento aleatorio de una particula en 2D")
    desplazamientos, trayectoria = simular_movimiento_2d()
    print("Primeros 10 desplazamientos:")
    print(desplazamientos[:10])
    print("Primeras 10 posiciones acumuladas:")
    print(trayectoria[:10])
    print("Posicion final de la particula:", trayectoria[-1])

    print("\nRETO 2: Tablero de ajedrez 8x8")
    tablero = crear_tablero_ajedrez()
    print(tablero)

    print("\nRETO 3: Valores unicos y frecuencias")
    array_ejemplo = np.array([4, 2, 7, 4, 2, 2, 9, 7, 4, 9, 9, 9, 1, 1, 4])
    valores_unicos, frecuencias = obtener_unicos_y_frecuencias(array_ejemplo)
    print("Array analizado:")
    print(array_ejemplo)
    print("Valores unicos:", valores_unicos)
    print("Frecuencias:", frecuencias)


if __name__ == "__main__":
    main()
