"""tabla_memoria.py
Muestra como esta organizada la memoria del Snake en MARIE.js.
Tambien guarda los datos del tablero que usa comida.py,
copiados de la seccion "Configuracion inicial" del codigo original.
"""

# ---- Datos del tablero (iguales al codigo MARIE.js) ----
LADO_TABLERO = 16                       # LadoTablero, DEC 16
TOTAL_CELDAS = 256                      # TotalCeldas, DEC 256
CELDAS_SERPIENTE_INICIAL = [134, 135, 136]  # CeldaSegmento1, 2 y 3 (cola -> cabeza)
FILA_CABEZA_INICIAL = 8                 # FilaCabezaInicial, DEC 8
COLUMNA_CABEZA_INICIAL = 8              # ColumnaCabezaInicial, DEC 8


def calcular_celda(fila, columna):
    """Igual que la subrutina CalcularCelda: celda = fila * 16 + columna."""
    return fila * LADO_TABLERO + columna


def mostrar_tabla_memoria():
    print()
    print("========== TABLA DE MEMORIA ==========")
    print()
    print(f"{'ELEMENTO':<22}| DIRECCIÓN O RANGO")
    print("-" * 22 + "+" + "-" * 20)
    print(f"{'Programa':<22}| ORG 100")
    print(f"{'Buffer de serpiente':<22}| 0A00 - 0AFF")
    print(f"{'Display':<22}| 0F00 - 0FFF")
    print(f"{'Tablero':<22}| 16 x 16")
    print(f"{'Celdas del tablero':<22}| 0 - 255")
    print()
    print("Programa (ORG 100):")
    print("  Las instrucciones empiezan en la dirección 100 (hexadecimal).")
    print("  Después de las instrucciones están los datos y variables")
    print("  (ColorFondo, CeldaComidaInicial, Largo, Puntaje, etc.).")
    print()
    print("Buffer de serpiente (0A00 - 0AFF):")
    print("  Cola circular de 256 palabras (BufferInicio = 0A00).")
    print("  Cada palabra guarda el NÚMERO DE CELDA de un segmento.")
    print("  PunteroCola apunta al segmento más viejo (la cola) y")
    print("  PunteroCabeza apunta a la cabeza. BufferFin = 0B00 solo marca")
    print("  el límite: al llegar ahí el puntero vuelve a 0A00.")
    print()
    print("Display (0F00 - 0FFF):")
    print("  Una palabra por celda; el valor guardado es el COLOR de la celda.")
    print("  Dirección de una celda = 0F00 + celda (DisplayInicio = 0F00).")
    print("  El juego lee estos colores para saber si una celda está libre,")
    print("  tiene comida o está ocupada por la serpiente.")
    print()
    print("Tablero y celdas (16 x 16, celdas 0 - 255):")
    print("  celda = fila * 16 + columna   (fila y columna de 0 a 15)")
    cabeza = calcular_celda(FILA_CABEZA_INICIAL, COLUMNA_CABEZA_INICIAL)
    print(f"  Ejemplo: fila 8, columna 8 -> celda {cabeza}"
          f" -> dirección {0x0F00 + cabeza:04X} en el display.")
    print("  La serpiente empieza en las celdas 134, 135 y 136.")
    print()
    print("Direcciones NO especificadas:")
    print("  Las direcciones exactas de cada variable e instrucción no están")
    print("  escritas en el código original: las asigna el ensamblador a partir")
    print("  de ORG 100. Se pueden ver en la tabla de símbolos de MARIE.js")
    print("  después de presionar Assemble.")
    print()
    print("======================================")
