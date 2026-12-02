"""generador.py
Archivo principal: muestra el menú y usa los otros cuatro archivos.

Ejecutar desde PowerShell:
    python generador.py

Todo se muestra en la terminal; no se crea ningún archivo.
"""

import sys

sys.dont_write_bytecode = True   # evita que Python cree la carpeta __pycache__

from comida import generar_comida, mostrar_comida
from colores import generar_colores, mostrar_colores
from movimientos import generar_codigos, mostrar_codigos
from tabla_memoria import mostrar_tabla_memoria


def pedir_opcion():
    """Pide un número del 1 al 6 hasta que sea válido."""
    while True:
        texto = input("Elige una opción (1-6): ").strip()
        if texto in ["1", "2", "3", "4", "5", "6"]:
            return int(texto)
        print("Escribe un número entero entre 1 y 6.")


def opcion_comida():
    mostrar_comida(generar_comida())


def opcion_colores():
    mostrar_colores(generar_colores())


def opcion_direcciones():
    mostrar_codigos(generar_codigos())


def opcion_todo():
    opcion_comida()
    opcion_colores()
    opcion_direcciones()
    mostrar_tabla_memoria()


def mostrar_menu():
    print()
    print("===== GENERADOR DE DATOS PARA SNAKE (MARIE.js) =====")
    print("1. Generar comida aleatoria.")
    print("2. Generar colores aleatorios.")
    print("3. Generar asignación aleatoria de direcciones.")
    print("4. Mostrar tabla de memoria.")
    print("5. Generar todo aleatoriamente.")
    print("6. Salir.")


def main():
    opciones = {
        1: opcion_comida,
        2: opcion_colores,
        3: opcion_direcciones,
        4: mostrar_tabla_memoria,
        5: opcion_todo,
    }
    while True:
        mostrar_menu()
        opcion = pedir_opcion()
        if opcion == 6:
            print("Programa terminado.")
            break
        opciones[opcion]()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):   # Ctrl+C o fin de la entrada
        print()
        print("Programa terminado.")
