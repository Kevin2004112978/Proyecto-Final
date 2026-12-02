"""colores.py
Genera colores aleatorios para ColorFondo, ColorCuerpo, ColorCabeza y ColorComida.

El display de MARIE.js usa colores de 15 bits:  0RRRRRGGGGGBBBBB
(5 bits de rojo, 5 de verde y 5 de azul; cada canal va de 0 a 31).
"""

import random

NOMBRES = ["ColorFondo", "ColorCuerpo", "ColorCabeza", "ColorComida"]

# Diferencia minima entre dos colores (suma de las diferencias de rojo,
# verde y azul; el maximo posible es 31 + 31 + 31 = 93).
DIFERENCIA_MINIMA = 30


def armar_color(rojo, verde, azul):
    """Une los tres canales en un valor de 15 bits (0000 a 7FFF)."""
    return rojo * 1024 + verde * 32 + azul


def separar_color(color):
    """Hace lo contrario de armar_color: devuelve (rojo, verde, azul)."""
    return color // 1024, (color // 32) % 32, color % 32


def diferencia(color1, color2):
    r1, v1, a1 = separar_color(color1)
    r2, v2, a2 = separar_color(color2)
    return abs(r1 - r2) + abs(v1 - v2) + abs(a1 - a2)


def colores_validos(colores):
    """True si todos los pares de colores se diferencian lo suficiente.
    Ademas el juego necesita que sean distintos, porque reconoce
    la comida, el fondo y la serpiente por su color."""
    for i in range(len(colores)):
        for j in range(i + 1, len(colores)):
            if diferencia(colores[i], colores[j]) < DIFERENCIA_MINIMA:
                return False
    return True


def generar_colores():
    """Devuelve un diccionario {nombre de variable: color}."""
    while True:
        colores = []
        for _ in NOMBRES:
            colores.append(armar_color(random.randint(0, 31),
                                       random.randint(0, 31),
                                       random.randint(0, 31)))
        if colores_validos(colores):
            return dict(zip(NOMBRES, colores))


def mostrar_colores(colores):
    print()
    print("========== COLORES ALEATORIOS ==========")
    print()
    for nombre in NOMBRES:
        print(f"{nombre}, HEX {colores[nombre]:04X}")
    print()
    print("========================================")
