# juego.py · Punto de entrada y manejo de la interfaz (Fase 4)
# Requisitos que cubre: RF-01, RF-02, RF-03, RF-04, RF-07, RF-10
# Aquí manejamos los input() y print(), la lógica está en game_logic.py

import game_logic


def mostrar_tablero(tablero):
    """Imprime el tablero en la consola de forma visual."""
    print(f"\n  {tablero[1]} | {tablero[2]} | {tablero[3]} ")
    print(" -----------")
    print(f"  {tablero[4]} | {tablero[5]} | {tablero[6]} ")
    print(" -----------")
    print(f"  {tablero[7]} | {tablero[8]} | {tablero[9]} \n")


def jugar_partida_local():
    """Ejecuta una partida completa entre dos jugadores."""
    tablero = game_logic.crear_tablero()
    jugadas_realizadas = 0
    turno = 1  # 1 = Jugador 1 (X), 2 = Jugador 2 (O)

    # Bucle principal de la partida
    while True:
        mostrar_tablero(tablero)
        ficha = "X" if turno == 1 else "O"
        print(f"Turno del Jugador {turno} ({ficha})")

        # Bucle para validar la jugada (se repite hasta que sea válida)
        while True:
            jugada_input = input("Elige una casilla (1-9): ")
            es_valida, resultado = game_logic.validar_jugada(jugada_input, tablero)

            if es_valida:
                casilla_elegida = resultado
                break  # Sale del bucle de validación porque la jugada es correcta
            else:
                print(resultado)  # Imprime el mensaje de error devuelto por game_logic

        # Actualizamos el tablero con la ficha
        game_logic.actualizar_tablero(tablero, casilla_elegida, ficha)
        jugadas_realizadas += 1

        # Revisamos si alguien ganó o empató
        estado_fin = game_logic.decidir_fin(tablero, jugadas_realizadas)

        if estado_fin == 1:
            mostrar_tablero(tablero)
            print("¡Ganaste Jugador 1!")
            break  # Termina la partida
        elif estado_fin == 2:
            mostrar_tablero(tablero)
            print("¡Ganaste Jugador 2!")
            break  # Termina la partida
        elif estado_fin == 3:
            mostrar_tablero(tablero)
            print("Empate")
            break  # Termina la partida

        # Si nadie ganó, cambiamos el turno al otro jugador
        turno = 2 if turno == 1 else 1


def main():
    """Menú principal."""
    opcion = ""
    while opcion != "2":
        print("\n===== TRES EN RAYA · CodePlay =====")
        print("1. Jugar partida local (2 jugadores)")
        print("2. Salir")
        opcion = input("Elige una opción (1 o 2): ")

        if opcion == "1":
            jugar_partida_local()
        elif opcion == "2":
            print("¡Gracias por jugar!")
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
