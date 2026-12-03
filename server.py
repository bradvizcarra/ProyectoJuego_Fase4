
import socket

import game_logic
import juego

HOST = "0.0.0.0"   # escucha en todas las interfaces de la red LAN
PUERTO = 5000


def tablero_a_texto(tablero):
    """Convierte el tablero (diccionario) en un texto de 9 caracteres."""
    texto = ""
    for casilla in range(1, 10):
        texto = texto + tablero[casilla]
    return texto


def texto_resultado(fin):
    """Devuelve el mensaje final según el valor de decidir_fin (vacío si continúa)."""
    if fin == 1:
        return "¡Ganaste Jugador 1!"
    elif fin == 2:
        return "¡Ganaste Jugador 2!"
    elif fin == 3:
        return "Empate"
    return ""


def enviar_estado(conexion, tablero, turno, fin, aviso):
    """Envía al cliente el tablero, el turno, el fin y el aviso."""
    mensaje = tablero_a_texto(tablero) + str(turno) + str(fin) + "\n" + aviso + "\n"
    conexion.send(mensaje.encode())


def recibir_linea(conexion):
    """Recibe una línea de texto del cliente. Devuelve "" si el cliente se desconectó."""
    datos = b""
    while True:
        byte = conexion.recv(1)
        if byte == b"" or byte == b"\n":
            break
        datos = datos + byte
    return datos.decode()


def pedir_jugada_local(tablero):
    """Pide la jugada al Jugador 1 (en el servidor) hasta que sea válida."""
    while True:
        jugada = input("Elige una casilla (1-9): ")
        es_valida, resultado = game_logic.validar_jugada(jugada, tablero)
        if es_valida:
            break
        print(resultado)
    return resultado


def recibir_jugada_del_cliente(conexion, tablero, turno):
    """
    Espera la jugada del Jugador 2. Mientras sea inválida, le envía el error y
    vuelve a esperar. Devuelve la casilla (1-9), o 0 si el cliente se desconectó.
    """
    while True:
        jugada = recibir_linea(conexion)
        if jugada == "":
            print("El Jugador 2 se desconectó.")
            return 0
        es_valida, resultado = game_logic.validar_jugada(jugada, tablero)
        if es_valida:
            break
        enviar_estado(conexion, tablero, turno, 0, resultado)
    return resultado


def main():
    # 1. Crear el socket, enlazarlo al puerto y esperar la conexión
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # permite reiniciar el servidor enseguida
    servidor.bind((HOST, PUERTO))
    servidor.listen(1)
    print("Servidor listo en el puerto", PUERTO, "- esperando al Jugador 2...")
    conexion, direccion = servidor.accept()
    print("Jugador 2 conectado desde", direccion[0])

    # 2. Partida: el estado vive en el servidor
    tablero = game_logic.crear_tablero()
    jugadas = 0
    turno = 1
    fin = 0
    enviar_estado(conexion, tablero, turno, fin, "")

    while fin == 0:
        juego.mostrar_tablero(tablero)
        ficha = "X" if turno == 1 else "O"
        print(f"Turno del Jugador {turno} ({ficha})")

        if turno == 1:
            casilla = pedir_jugada_local(tablero)
        else:
            print("Esperando la jugada del Jugador 2...")
            casilla = recibir_jugada_del_cliente(conexion, tablero, turno)
            if casilla == 0:
                break   # el cliente se desconectó

        # 3. Procesar la jugada con las funciones de game_logic.py
        game_logic.actualizar_tablero(tablero, casilla, ficha)
        jugadas = jugadas + 1
        fin = game_logic.decidir_fin(tablero, jugadas)
        if fin == 0:
            turno = 2 if turno == 1 else 1

        # 4. Enviar el resultado al cliente
        enviar_estado(conexion, tablero, turno, fin, texto_resultado(fin))

    if fin != 0:
        juego.mostrar_tablero(tablero)
        print(texto_resultado(fin))
    conexion.close()
    servidor.close()


if __name__ == "__main__":
    main()