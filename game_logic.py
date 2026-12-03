# game_logic.py · Lógica pura del Tres en Raya (Fase 4)
# Requisitos que cubre: RF-05, RF-06 (validación), RF-08, RF-09 (ganador y empate)
# Nota: Este archivo no usa input() ni print(). Todo se maneja con funciones.


def crear_tablero():
    """
    Crea y devuelve un tablero vacío representado por un diccionario.
    Las claves son las casillas del 1 al 9.
    """
    return {1: "1", 2: "2", 3: "3", 4: "4", 5: "5", 6: "6", 7: "7", 8: "8", 9: "9"}


def validar_jugada(jugada, tablero):
    """
    Valida el formato y las reglas de la jugada.
    Devuelve una tupla: (True, numero_casilla) si es válida, o (False, mensaje_error) si es inválida.
    """
    # 1. Validación de formato: ¿Es un número?
    if not jugada.isdigit():
        return False, "Entrada inválida. Escribe un número del 1 al 9."

    num = int(jugada)

    # 2. Validación de formato: ¿Está entre 1 y 9?
    if num < 1 or num > 9:
        return False, "Entrada inválida. Escribe un número del 1 al 9."

    # 3. Validación de reglas: ¿La casilla está libre?
    if tablero[num] == "X" or tablero[num] == "O":
        return False, "Casilla ocupada. Elige otra."

    # Si pasó todas las pruebas, es válida
    return True, num


def actualizar_tablero(tablero, casilla, ficha):
    """
    Coloca la ficha (X u O) en la casilla indicada del tablero.
    Modifica el diccionario original.
    """
    tablero[casilla] = ficha
    return tablero


def decidir_fin(tablero, jugadas):
    """
    Decide el fin de la partida revisando las 8 líneas ganadoras.
    Devuelve:
    1 si gana el Jugador 1 (X)
    2 si gana el Jugador 2 (O)
    3 si hay empate
    0 si la partida continúa
    """
    # Las 8 combinaciones ganadoras (3 filas, 3 columnas, 2 diagonales)
    lineas_ganadoras = [
        (1, 2, 3),
        (4, 5, 6),
        (7, 8, 9),  # Filas
        (1, 4, 7),
        (2, 5, 8),
        (3, 6, 9),  # Columnas
        (1, 5, 9),
        (3, 5, 7),  # Diagonales
    ]

    # Revisamos si alguien ganó
    for a, b, c in lineas_ganadoras:
        if tablero[a] == tablero[b] == tablero[c] == "X":
            return 1  # Gana X
        if tablero[a] == tablero[b] == tablero[c] == "O":
            return 2  # Gana O

    # Si no hay ganador y ya se hicieron 9 jugadas, es empate
    if jugadas == 9:
        return 3

    # Si nada de lo anterior se cumple, el juego sigue
    return 0
