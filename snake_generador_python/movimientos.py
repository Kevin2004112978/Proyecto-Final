"""movimientos.py
Genera al azar los números que representan las cuatro direcciones
(DirArriba, DirAbajo, DirIzquierda, DirDerecha) y calcula las variables
que dependen de ellos en el código MARIE.js.

Qué usa el código MARIE.js (subrutina PedirDireccion y bloque 2.1):
  - Rango: rechaza la entrada si  entrada - 1 < 0  (Subt Uno) o si
    entrada - PrimerValorInvalido >= 0.  Todo lo que está dentro del
    rango se acepta.
  - Movimiento: compara la entrada con DirArriba, DirAbajo y DirIzquierda;
    si no es ninguna, mueve a la DERECHA.
  - Giro de 180: rechaza si  Direccion + entrada  es igual a
    SumaGiroVertical o a SumaGiroHorizontal.
  - Al empezar: Direccion = DirInicial (la serpiente mira a la derecha).

Por eso los cuatro números deben ser SEGUIDOS (por ejemplo 6, 7, 8, 9 en
cualquier orden): si hubiera un hueco, por ejemplo 5, 7, 8, 9, el 6 pasaría
el control de rango, no sería Arriba, Abajo ni Izquierda y movería a la
derecha. Y la línea "Subt Uno" de PedirDireccion debe restar el número
menor en vez de 1.
"""

import random

DIRECCIONES = ["Arriba", "Abajo", "Izquierda", "Derecha"]

VARIABLES = {"Arriba": "DirArriba", "Abajo": "DirAbajo",
             "Izquierda": "DirIzquierda", "Derecha": "DirDerecha"}

OPUESTA = {"Arriba": "Abajo", "Abajo": "Arriba",
           "Izquierda": "Derecha", "Derecha": "Izquierda"}

# Los números se eligen entre 1 y 9 (un solo dígito, fácil de escribir)
NUMERO_MINIMO = 1
NUMERO_MAXIMO = 9


def calcular_variables(codigos):
    """Calcula las variables relacionadas, igual que las usa el código MARIE.js."""
    return {
        "SumaGiroVertical": codigos["Arriba"] + codigos["Abajo"],
        "SumaGiroHorizontal": codigos["Izquierda"] + codigos["Derecha"],
        "DirInicial": codigos["Derecha"],
        "PrimerValorInvalido": max(codigos.values()) + 1,
    }


def giro_180_correcto(codigos):
    """Revisa todas las parejas (dirección actual, dirección nueva) igual que
    PedirDireccion: la suma solo debe coincidir con SumaGiroVertical o
    SumaGiroHorizontal cuando las dos direcciones son opuestas.
    Ejemplo de lo que se evita: Arriba = 2 y Abajo = 4 suman 6, y seguir
    derecho con el 3 también suma 6 (3 + 3), así que el juego lo rechazaría."""
    variables = calcular_variables(codigos)
    sumas_180 = [variables["SumaGiroVertical"], variables["SumaGiroHorizontal"]]
    for actual in DIRECCIONES:
        for nueva in DIRECCIONES:
            rechazada = codigos[actual] + codigos[nueva] in sumas_180
            es_opuesta = nueva == OPUESTA[actual]
            if rechazada != es_opuesta:
                return False
    return True


def generar_codigos():
    """Elige 4 números seguidos al azar (entre 1 y 9), los reparte al azar
    entre las direcciones y repite hasta que el giro de 180 funcione bien."""
    while True:
        inicio = random.randint(NUMERO_MINIMO, NUMERO_MAXIMO - 3)
        numeros = [inicio, inicio + 1, inicio + 2, inicio + 3]
        random.shuffle(numeros)
        codigos = dict(zip(DIRECCIONES, numeros))
        if giro_180_correcto(codigos):
            return codigos


def direccion_menor(codigos):
    """Nombre de la variable que tiene el número más pequeño."""
    menor = min(codigos, key=codigos.get)
    return VARIABLES[menor]


def mostrar_codigos(codigos):
    variables = calcular_variables(codigos)
    print()
    print("========== MOVIMIENTOS ALEATORIOS ==========")
    print()
    print("ASIGNACIÓN ALEATORIA DE DIRECCIONES")
    print()
    for direccion in DIRECCIONES:
        print(f"{VARIABLES[direccion]}, DEC {codigos[direccion]}")
    print()
    print("Códigos generados:")
    print()
    for direccion in DIRECCIONES:
        print(f"{codigos[direccion]} = {direccion}")
    print()
    print("Variables relacionadas (cámbialas también en la sección de datos):")
    print()
    print(f"SumaGiroVertical, DEC {variables['SumaGiroVertical']}")
    print(f"SumaGiroHorizontal, DEC {variables['SumaGiroHorizontal']}")
    print(f"DirInicial, DEC {variables['DirInicial']}")
    print(f"PrimerValorInvalido, DEC {variables['PrimerValorInvalido']}")
    print()
    print("Instrucción que debes cambiar en la subrutina PedirDireccion")
    print("(la primera 'Subt Uno', justo después de 'Store DireccionPedida'):")
    print()
    print(f"    Subt Uno   ->   Subt {direccion_menor(codigos)}")
    print()
    print("Así el juego rechaza los números menores que el código más pequeño.")
    print(f"Solo se aceptan del {min(codigos.values())} al "
          f"{max(codigos.values())}; cualquier otro número se ignora.")
    print()
    print("============================================")
