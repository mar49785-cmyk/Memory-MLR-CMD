"""Hito M3 — Memory. Estadísticas de las partidas.

Completa las cinco funciones. Este módulo tiene el mismo formato que el examen práctico y
que el Control 2 (que usa datos muy parecidos a éstos, pero no idénticos): un CSV, dos
NamedTuple obligatorias y funciones que leen, filtran, agregan y ordenan esos datos.
NO cambies los nombres de las funciones, sus parámetros ni
los campos de las NamedTuple: el motor usa `lee_partidas` y `ranking` para pintar la
clasificación al terminar una partida.

Puedes añadir todas las funciones auxiliares que quieras. Escribe sus pruebas en
memory_stats_test.py y ejecuta ese módulo para probarlas.
"""

import csv
from datetime import datetime
from collections import defaultdict
from typing import NamedTuple, Optional

Tablero = NamedTuple("Tablero", [
    ("filas", int),
    ("columnas", int),
])

Partida = NamedTuple("Partida", [
    ("id_partida", str),
    ("jugador", str),
    ("fecha", datetime),
    ("tablero", Tablero),
    ("movimientos", int),
    ("parejas", int),
    ("segundos", int),
    ("dificultad", str),
])


def lee_partidas(ruta: str) -> list:
    """Ejercicio 1."""
    result = []
    with open(ruta, encoding="UTF-8") as f:
        lector = csv.reader(f)
        next(lector)
        for (
            id_partida,
            jugador,
            fecha,
            filas,
            columnas,
            movimientos,
            parejas,
            segundos,
            dificultad,
        ) in lector:
            id_partida = id_partida.strip()
            jugador = jugador.strip()
            fecha = datetime.strptime(fecha.strip(), "%Y-%m-%d %H:%M")
            filas = int(filas.strip())
            columnas = int(columnas.strip())
            tablero = Tablero(filas,columnas)
            movimientos = int(movimientos.strip())
            parejas = int(parejas.strip())
            segundos = int(segundos.strip())
            dificultad = dificultad.strip()
            result.append(
                Partida(
                    id_partida,
                    jugador,
                    fecha,
                    tablero,
                    movimientos,
                    parejas,
                    segundos,
                    dificultad,
                )
            )
    return result


def ranking(partidas: list, dificultad: Optional[str] = None, n: int = 3) -> list:
    """Ejercicio 2."""
    if n <= 0:
        return []
    res = []
    terminadas = [p for p in partidas if p.parejas == (p.tablero.filas*p.tablero.columnas)//2]
    if dificultad is not None:
        terminadas = [p for p in terminadas if p.dificultad == dificultad]
    ordenadas = sorted(terminadas, key=lambda x: (x.movimientos, x.segundos, x.fecha))
    for p in ordenadas[:n]:
        res.append((p.jugador, p.movimientos, p.segundos))
    return res


def jugador_con_mas_victorias(partidas: list) -> tuple:
    """Ejercicio 3."""
    dicc = defaultdict(int)
    for p in partidas:
        parejas_encontradas = (p.tablero.filas* p.tablero.columnas)//2
        if parejas_encontradas == p.parejas:
            dicc[p.jugador] += 1
    if not dicc:
        return (None, 0)
    lista_ordenada = sorted(dicc.items(), key = lambda x: (-x[1], x[0]))
    return lista_ordenada[0]


def mejor_tiempo_por_tablero(partidas: list) -> dict:
    """Ejercicio 4."""
    dicc = defaultdict(list)
    for p in partidas:
        parejas_encontradas = (p.tablero.filas*p.tablero.columnas)//2
        if parejas_encontradas==p.parejas:
            dicc[p.tablero].append((p.jugador,p.segundos,p.fecha))
    result = defaultdict(tuple)
    for tablero,jugador_segundos in dicc.items():
        jugador_mas_rapido = min(jugador_segundos, key=lambda x:(x[1],x[2]))
        result[tablero]=(jugador_mas_rapido[0],jugador_mas_rapido[1])
    return result


def partidas_por_mes(partidas: list[Partida], jugador: Optional[str] = None) -> dict:
    """Ejercicio 5."""
    dicc = defaultdict(int)
    partidas = [p for p in partidas if jugador is None or p.jugador==jugador]
    for partida in partidas:
        dicc[partida.fecha.strftime("%Y-%m")]+=1
    return dicc

def resumen_jugador(partidas: list[Partida], jugador: str,) -> dict[str, Optional[int]]:
    partidas_jugador = [p for p in partidas if p.jugador == jugador]
    terminadas = [
        p
        for p in partidas_jugador
        if p.parejas == (p.tablero.filas * p.tablero.columnas) // 2
    ]
    mejor_tiempo: Optional[int] = None
    mejores_movimientos: Optional[int] = None
    for partida_item in terminadas:
        if mejor_tiempo is None or partida_item.segundos < mejor_tiempo:
            mejor_tiempo = partida_item.segundos
        if (
            mejores_movimientos is None
            or partida_item.movimientos < mejores_movimientos
        ):
            mejores_movimientos = partida_item.movimientos
    return {
        "jugadas": len(partidas_jugador),
        "victorias": len(terminadas),
        "mejor_tiempo": mejor_tiempo,
        "mejores_movimientos": mejores_movimientos,
    }