

import socket

import juego

HOST = "127.0.0.1"   # IP del servidor (127.0.0.1 = esta misma computadora)
PUERTO = 5000


def texto_a_tablero(texto):
    """Convierte los primeros 9 caracteres del texto en el diccionario del tablero."""
    tablero = {}
    for i in range(9):
        tablero[i + 1] = texto[i]
    return tablero


def recibir_linea(conexion):
    """Recibe una línea de texto del servidor. Devuelve "" si se perdió la conexión."""
    datos = b""
    while True:
        byte = conexion.recv(1)
        if byte == b"" or byte == b"\n":
            break
        datos = datos + byte
    return datos.decode()


def main():
    # 1. Conectarse al servidor
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.connect((HOST, PUERTO))
    print("Conectado al servidor. Eres el Jugador 2 (O).")

    while True:
        # 2. Recibir el resultado que envía el servidor
        estado = recibir_linea(cliente)
        if estado == "":
            print("Se perdió la conexión con el servidor.")
            break
        aviso = recibir_linea(cliente)

        tablero = texto_a_tablero(estado)
        turno = int(estado[9])
        fin = int(estado[10])

        # 3. Mostrar el resultado
        juego.mostrar_tablero(tablero)
        if aviso != "":
            print(aviso)
        if fin != 0:
            break   # la partida terminó

        # 4. Enviar la jugada (solo en el turno del Jugador 2)
        if turno == 2:
            print("Turno del Jugador 2 (O)")
            jugada = input("Elige una casilla (1-9): ")
            if jugada == "":
                jugada = " "   # una línea vacía no se distinguiría de una desconexión
            cliente.send((jugada + "\n").encode())
        else:
            print("Esperando la jugada del Jugador 1...")

    cliente.close()


if __name__ == "__main__":
    main()