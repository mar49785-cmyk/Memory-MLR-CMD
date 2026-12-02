# Comprobaciones visibles de M3

## Parte 1 · El juego

Prueba las funciones de lógica antes de abrir la interfaz gráfica (el bloque final de
`logic_student.py` es un buen punto de partida):

- `descubre_carta` devuelve `False` para una posición fuera del tablero, para una carta
  ya visible o encontrada y cuando ya hay dos cartas pendientes;
- nunca hay más de dos cartas en `"pendientes"`;
- `resuelve_turno` deja una pareja en `ENCONTRADA` y vuelve a ocultar dos símbolos
  distintos; en ambos casos suma un movimiento y vacía `"pendientes"`;
- `resuelve_turno` lanza `ValueError` si no hay exactamente dos cartas pendientes.

Después juega partidas de 2×4, 2×6 y 4×4 para comprobar la integración con el motor.

## Resultados tras prueba Parte 1:

Al ejecutar las pruebas de lógica sin interfaz (`python logic_student.py`) y jugar partidas en el motor (`python game.py`) con distintos tamaños (`2×4`, `2×6` y `4×4`):

- `descubre_carta` devuelve `False` y no modifica el estado ni `"pendientes"` cuando la coordenada está fuera del tablero (filas o columnas negativas o mayores o iguales que el tamaño), cuando la carta ya está `VISIBLE` o `ENCONTRADA`, o cuando ya hay dos cartas pendientes.
- En ningún momento hay más de dos posiciones en `"pendientes"` durante un turno.
- `resuelve_turno` marca ambas cartas como `ENCONTRADA` y suma `1` a `"parejas"` cuando coinciden en símbolo, o las devuelve a `OCULTA` cuando son distintas; en ambos casos incrementa `"movimientos"` en `1` y deja `"pendientes"` vacía.
- `resuelve_turno` lanza `ValueError` si se llama cuando no hay exactamente dos cartas pendientes.
- Al jugar partidas de `2×4`, `2×6` y `4×4`, el motor integra correctamente la lógica y permite completar el tablero y ganar.

## Parte 2 · Las estadísticas

Escribe en `memory_stats_test.py` una función de prueba por ejercicio y comprueba que
`python memory_stats_test.py` imprime los «Resultados esperados» del README. Además:

- `ranking(partidas, "FACIL", 5)` ordena bien los empates: a igualdad de movimientos, menos
  segundos; a igualdad de segundos, la partida más antigua;
- `ranking([])` y `partidas_por_mes([])` devuelven una lista y un diccionario vacíos;
- `jugador_con_mas_victorias` resuelve un empate por orden alfabético: los datos de ejemplo
  no traen ninguno, así que pruébalo con una lista pequeña de `Partida` hecha a mano;
- en `mejor_tiempo_por_tablero`, la partida más rápida del tablero 6×6 no está terminada y
  no debe salir;
- al completar una partida en el juego, la tuya aparece en `data/mis_partidas.csv` y, si
  es de las mejores de su dificultad, en la clasificación.

## Resultados tras pruebas Parte 2:

Al ejecutar `python memory_stats_test.py` desde la raíz del proyecto leyendo `./data/partidas.csv`:

- `lee_partidas` carga las 73 partidas en orden, convierte los tipos (`int`, `datetime`) y construye `Tablero` y `Partida`, coincidiendo con las dos primeras (`P001`, `P002`) y las dos últimas (`P072`, `P073`) de los resultados esperados.
- `ranking` filtra partidas terminadas, aplica el filtro de `dificultad` cuando no es `None` y ordena por menos movimientos, luego menos segundos y, ante igualdad en ambos, por fecha más antigua (`p.fecha`), coincidiendo con los casos `None` (top 3), `"DIFICIL"` (top 3) y `"FACIL"` (top 5).
- `ranking([])` devuelve `[]` y `partidas_por_mes([])` devuelve `{}`.
- `jugador_con_mas_victorias` devuelve `("Aitana Rey", 11)` sobre `data/partidas.csv`, `(None, 0)` cuando no hay partidas terminadas y resuelve los empates en victorias eligiendo el nombre anterior en orden alfabético en las pruebas manuales.
- `mejor_tiempo_por_tablero` considera solo partidas terminadas y desempata por fecha más antigua, por lo que en el tablero `6×6` excluye partidas incompletas más rápidas y muestra a `Aitana Rey` con `151` segundos.
- `partidas_por_mes` agrupa por `"YYYY-MM"` y filtra por jugador cuando se indica (`None`, `"Bruno Salas"` y `"Nadie"`).
- Al completar una partida en el juego, el registro se guarda en `data/mis_partidas.csv` y la clasificación se muestra en el panel final cuando hay datos disponibles.
