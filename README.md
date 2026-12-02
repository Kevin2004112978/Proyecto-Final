# Snake en MARIE

Proyecto final de **Organización de Computadores (USFQ)**: un juego de Snake por turnos escrito completamente en el ensamblador de **MARIE**, una arquitectura didáctica de 16 bits, y probado en el simulador [MARIE.js](https://marie.js.org).

**Autores:** Kevin Barrera, Jalil Chano y Juan Pablo Bastidas.

📄 **Paper del proyecto (Overleaf):** [abrir en Overleaf](https://www.overleaf.com/project/6b0ba075ff29986c185250c0/share#fda156bdad80403e471be5cad1ed1b5e026714959dc662e8)

## Contenido del repositorio

| Archivo / carpeta | Descripción |
|---|---|
| `Codigo.mas` | Programa completo del juego en ensamblador MARIE (376 palabras, ensambla sin errores en MARIE.js). |
| `snake_generador_python/` | Herramienta auxiliar en Python (solo biblioteca estándar) que genera al azar las posiciones de comida, los colores y las teclas de dirección. No forma parte del juego: solo prepara los datos. |
| `Script.zip` | La misma herramienta de Python, comprimida tal como se entregó. |
| `Poster.pdf` | Póster del proyecto. |

## Cómo jugar

1. Abre [MARIE.js](https://marie.js.org), carga `Codigo.mas`, presiona **Assemble** y luego **Continue**. Se dibuja el tablero.
2. En el panel **Inputs** escribe un número y presiona Enter. Cada número es un turno y la serpiente avanza una celda:
   - `1` = arriba, `2` = abajo, `3` = izquierda, `4` = derecha
   - Estas teclas se pueden cambiar en `DirArriba`, `DirAbajo`, `DirIzquierda` y `DirDerecha`.
3. Cualquier otro número se ignora, al igual que un giro de 180°.
4. El **Output log** muestra el puntaje al inicio y cada vez que la serpiente come.
5. El juego termina con `999` si la serpiente choca contra la pared o contra su cuerpo, y con `888` si llena el tablero.

## Cómo funciona

- **Tablero:** el display de 16 × 16 de MARIE.js (memoria `0F00`–`0FFF`, una palabra por celda; `celda = fila*16 + columna`).
- **Colores (15 bits):** fondo azul `001F`, cuerpo negro `0000`, cabeza blanca `7FFF`, comida roja `7C00`.
- **Serpiente:** se guarda en una **cola circular** de 256 palabras (`0A00`–`0AFF`), así que avanzar cuesta lo mismo sin importar el largo.
- **Colisiones:** se lee el color de la celda destino en el display; una sola lectura indica si está vacía, si hay comida o si hay pared/cuerpo.
- **Comida:** las 10 posiciones salen de una tabla (`TablaComida`), sin números aleatorios; si la celda está ocupada, la comida aparece en la siguiente celda libre.

| Zona de memoria | Direcciones |
|---|---|
| Programa y datos | `0100`–`0277` |
| Cola circular (serpiente) | `0A00`–`0AFF` |
| Display 16 × 16 | `0F00`–`0FFF` |

## Herramienta en Python

```powershell
cd snake_generador_python
python generador.py
```

Muestra un menú para generar posiciones de comida, colores, códigos de dirección o la tabla de memoria. Todo se imprime en la terminal y no se crea ningún archivo.

## Referencias

1. L. Null y J. Lobur, *The Essentials of Computer Organization and Architecture*, 5.ª ed. Jones & Bartlett Learning, 2019.
2. MARIE.js Team, "MARIE.js: a JavaScript simulator for the MARIE architecture." marie.js.org
3. Python Software Foundation, "random — Generate pseudorandom numbers," Python 3 Documentation.
