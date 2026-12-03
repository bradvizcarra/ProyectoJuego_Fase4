# Tres en raya (CodePlay)

Proyecto integrador de primer nivel · Lógica de Programación · UIDE · Paralelo B

Juego por turnos para dos jugadores con modo local y, más adelante, modo multijugador cliente-servidor en red LAN.

## Integrantes

- Marshall Rivadeneira
- Brad Vizcarra

## Cómo ejecutarlo

Requiere Python 3. Desde la carpeta del repositorio:

python juego.py (menú)
python game_logic.py (validación de la jugada y fin de la partida)

## Estructura del repositorio

| Archivo | Qué hace | Estado |
|---|---|---|
| `juego.py` | Menú que se repite hasta «Salir». | Terminado |
| `game_logic.py` | Validación de jugadas y fin de partida. | Terminado |
| `server.py` | Funcionalidad del servidor (Jugador 1). | Pendiente |
| `client.py` | Funcionalidad del cliente (Jugador 2). | Pendiente |
| `diseno/` | Diagramas `.rap` de la Fase 2. | Subido |

## Funciones

El tablero se guarda en un diccionario con las claves del 1 al 9. Una casilla vacía guarda su número y una casilla ocupada guarda `"X"` o `"O"`.

| Función | Archivo | Recibe | Devuelve | Diagrama de la Fase 2 |
|---|---|---|---|---|
| `crear_tablero()` | `game_logic.py` | Nada | Diccionario con las casillas del 1 al 9 | DF1 (inicializar el tablero) |
| `validar_jugada(jugada, tablero)` | `game_logic.py` | Texto de la jugada y tablero | `(True, casilla)` o `(False, mensaje)` | DF2 |
| `actualizar_tablero(tablero, casilla, ficha)` | `game_logic.py` | Tablero, casilla y ficha | Tablero actualizado | DF1 (colocar la ficha) |
| `decidir_fin(tablero, jugadas)` | `game_logic.py` | Tablero y número de jugadas | 1 (gana J1), 2 (gana J2), 3 (empate) o 0 (continúa) | DF3 |
| `mostrar_tablero(tablero)` | `juego.py` | Tablero | Nada (imprime el tablero) | DF1 (salida del tablero) |
| `jugar_partida_local()` | `juego.py` | Nada | Nada | DF1 (bucle de partida) |
| `main()` | `juego.py` | Nada | Nada | DF1 (bucle del menú) |
| `tablero_a_texto(tablero)` | `server.py` | Tablero | Texto de 9 caracteres | Diagramas de arquitectura |
| `texto_resultado(fin)` | `server.py` | Valor de `decidir_fin` | Mensaje final (vacío si continúa) | DF3 |
| `enviar_estado(conexion, tablero, turno, fin, aviso)` | `server.py` | Conexión, estado de la partida y aviso | Nada (envía información al cliente) | Diagramas de arquitectura |
| `recibir_linea(conexion)` | `server.py` y `client.py` | Conexión | Una línea de texto (`""` si se desconectó) | Diagramas de arquitectura |
| `pedir_jugada_local(tablero)` | `server.py` | Tablero | Casilla válida del Jugador 1 | DF2 |
| `recibir_jugada_del_cliente(conexion, tablero, turno)` | `server.py` | Conexión, tablero y turno | Casilla válida del Jugador 2 (0 si se desconectó) | DF2 |
| `texto_a_tablero(texto)` | `client.py` | Texto de 9 caracteres | Diccionario del tablero | Diagramas de arquitectura |

`server.py` procesa las jugadas utilizando las funciones `validar_jugada`, `actualizar_tablero` y `decidir_fin` de `game_logic.py`. De esta manera, no repite la lógica del juego.

## Mensajes entre el cliente y el servidor (socket TCP)

| Mensaje | Origen → Destino | Contenido | Cuándo se envía |
|---|---|---|---|
| Jugada | Cliente → Servidor | Una línea con lo que escribió el Jugador 2 | Durante el turno del Jugador 2 |
| Estado | Servidor → Cliente | Línea 1: 9 casillas + turno + fin. Línea 2: aviso (error o resultado) | Al iniciar y después de cada jugada o error |


## Cambios desde la Fase 3

- El tablero pasó de las variables `c1`…`c9` a un diccionario.
- La validación (DF2) y el fin de la partida (DF3) pasaron a funciones de `game_logic.py` sin `input()` ni `print()`.
- `juego.py` ahora ejecuta la partida local completa (antes «Jugar» solo mostraba un mensaje).
- Los dos jugadores usan el mismo código; solo cambia el turno.
- `server.py` y `client.py` implementan el modo multijugador por sockets TCP.

## Video explicativo

[Enlace al video](https://drive.google.com/file/d/1bQtCYbi0Y4dMP0MReRB3UpSYqcGKU4sJ/view?usp=sharing) (máximo 5 minutos: una partida completa con una jugada inválida y la explicación de dos funciones de "game_logic.py").

## Licencia

Este proyecto se distribuye bajo la licencia MIT. El texto completo está en el archivo "LICENSE".

## Declaración de autoría

Declaramos que el código de este repositorio fue escrito por los integrantes del equipo, salvo los recursos citados en la sección «Créditos».

## Créditos

| Recurso (código, librería, imagen, etc.) | Autor o fuente | Dónde se usa | Licencia |
|---|---|---|---|
| Biblioteca estándar de Python (`socket`) | Fundación de Software Python | `server.py`, `client.py` | Licencia PSF |
| Código de terceros | Ninguno | — | — |

## Uso de IA

| Herramienta | Para qué la usamos | Qué revisamos o cambiamos nosotros |
|---|---|---|
| Claudio | Se utiliza para verificar los códigos, comprobar que se ejecuten correctamente y que los resultados sean los esperados. | Revisamos que las salidas del juego sean las indicadas, que no existan errores en el código y que la partida se ejecute correctamente. |
