"""comida.py
Genera 10 posiciones aleatorias para la variable CeldaComidaInicial.
"""

import random

from tabla_memoria import TOTAL_CELDAS, CELDAS_SERPIENTE_INICIAL

CANTIDAD_POSICIONES = 10


def generar_comida():
    """Devuelve 10 celdas distintas entre 0 y 255, sin usar 134, 135 ni 136."""
    posiciones = []
    while len(posiciones) < CANTIDAD_POSICIONES:
        celda = random.randint(0, TOTAL_CELDAS - 1)
        if celda not in CELDAS_SERPIENTE_INICIAL and celda not in posiciones:
            posiciones.append(celda)
    return posiciones


def mostrar_comida(posiciones):
    print()
    print("========== COMIDA ALEATORIA ==========")
    print()
    print("Posiciones aleatorias de comida:")
    print()
    for numero, celda in enumerate(posiciones, start=1):
        print(f"{numero}. CeldaComidaInicial, DEC {celda}")
    print()
    print("Tu código usa UNA sola: copia la que quieras en CeldaComidaInicial.")
    print("Es la celda donde el juego EMPIEZA a buscar la comida; si no está")
    print("libre, el juego usa la siguiente libre.")
    print()
    print("======================================")
