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
| `juego.py` | Menú que se repite hasta «Salir» (parte de DF1). La opción «Jugar» por ahora solo muestra un mensaje. | Terminado |
| `game_logic.py` | Validación de la jugada (DF2) y fin de la partida (DF3) | Terminado |
| `server.py` | Comentario con lo que hará el servidor (Jugador 1) | Pendiente |
| `client.py` | Comentario con lo que hará el cliente (Jugador 2) | Pendiente |
| `diseno/` | Diagramas `.rap` de la Fase 2 | Subido |

## Funciones

El tablero se guarda en un diccionario con las claves 1 a 9 (una casilla vacía guarda su número y una ocupada guarda `"X"` o `"O"`).

| Función | Archivo | Recibe | Devuelve | Diagrama de la Fase 2 |
| `crear_tablero()` | `game_logic.py` | nada | diccionario con las casillas 1 a 9 | DF1 (inicializar el tablero) |
| `validar_jugada(jugada, tablero)` | `game_logic.py` | texto de la jugada, tablero | `(True, casilla)` o `(False, mensaje)` | DF2 |
| `actualizar_tablero(tablero, casilla, ficha)` | `game_logic.py` | tablero, casilla, ficha | el tablero actualizado | DF1 (colocar la ficha) |
| `decidir_fin(tablero, jugadas)` | `game_logic.py` | tablero, número de jugadas | 1 (gana J1), 2 (gana J2), 3 (empate) o 0 (continúa) | DF3 |
| `mostrar_tablero(tablero)` | `juego.py` | tablero | nada (imprime) | DF1 (Output del tablero) |
| `jugar_partida_local()` | `juego.py` | nada | nada | DF1 (Loop de partida) |
| `main()` | `juego.py` | nada | nada | DF1 (Loop del menú) |
| `tablero_a_texto(tablero)` | `server.py` | tablero | texto de 9 caracteres | Diagrama de arquitectura |
| `texto_resultado(fin)` | `server.py` | valor de `decidir_fin` | mensaje final (vacío si continúa) | DF3 |
| `enviar_estado(conexion, tablero, turno, fin, aviso)` | `server.py` | conexión, estado de la partida, aviso | nada (envía al cliente) | Diagrama de arquitectura |
| `recibir_linea(conexion)` | `server.py` y `client.py` | conexión | una línea de texto (`""` si se desconectó) | Diagrama de arquitectura |
| `pedir_jugada_local(tablero)` | `server.py` | tablero | casilla válida del Jugador 1 | DF2 |
| `recibir_jugada_del_cliente(conexion, tablero, turno)` | `server.py` | conexión, tablero, turno | casilla válida del Jugador 2 (0 si se desconectó) | DF2 |
| `texto_a_tablero(texto)` | `client.py` | texto de 9 caracteres | diccionario del tablero | Diagrama de arquitectura |

`server.py` procesa las jugadas con `validar_jugada`, `actualizar_tablero` y `decidir_fin` de `game_logic.py`; no repite la lógica del juego.

## Mensajes entre el cliente y el servidor (socket TCP)

| Mensaje | Origen → Destino | Contenido | Cuándo se envía |
| Jugada | Cliente → Servidor | una línea con lo que escribió el Jugador 2 | En el turno del Jugador 2 |
| Estado | Servidor → Cliente | línea 1: 9 casillas + turno + fin; línea 2: aviso (error o resultado) | Al empezar y después de cada jugada o error |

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

| Recurso (código, librería, imagen…) | Autor o fuente | Dónde se usa | Licencia |
| Biblioteca estándar de Python (`socket`) | Python Software Foundation | `server.py`, `client.py` | PSF License |
| Código de terceros | Ninguno | — | — |

### Uso de IA

| Herramienta | Para qué la usamos | Qué revisamos o cambiamos nosotros |
| Claude | Se utilizo para verificar los códigos, que se ejecuten correctamente y que el resultado sea el esperado | Revisamos que las salidas del juego sean las indicadas y que no haya algun error en el codigo, que la partida se ejecute correctamente sin alguna dificultad |
