from typing import Optional

from memory_stats import (
    Partida,
    jugador_con_mas_victorias,
    lee_partidas,
    mejor_tiempo_por_tablero,
    partidas_por_mes,
    ranking,
)

# Escribe aquí una función de prueba por ejercicio (test_lee_partidas, ...) y llámalas desde
# el bloque de abajo con los parámetros de los «Resultados esperados» del README.
def test_lee_partidas(partidas:list[Partida])->None:
    print("TEST lee_partidas")
    print(f"Número de partidas leídas: {len(partidas)}")
    print("Las dos primeras partidas son: ")
    for partida_item in partidas[:2]:
        print(partida_item)
    for partida_item in partidas[-2:]:
        print(partida_item)

def test_ranking(partidas: list[Partida], dificultad: Optional[str], n:int)->None:
    ranking_partidas = ranking(partidas, dificultad, n)
    print("TEST ranking")
    print(f"Las {n} mejores partidas de dificultad {dificultad} son:")
    for jugador_nombre, movs, segs in ranking_partidas:
        print(f"{jugador_nombre} con {movs} movimientos en {segs} segundos")

def test_jugador_con_mas_victorias(partidas: list[Partida])->None:
    jugador_top, victorias = jugador_con_mas_victorias(partidas)
    print("TEST jugador_con_mas_victorias")
    print(
        f"El jugador con más victorias es {jugador_top} "
        f"con {victorias} partidas terminadas."
    )
def test_mejor_tiempo_por_tablero(partidas: list[Partida])->None:
    print("TEST mejor_tiempo_por_tablero")
    mejores = mejor_tiempo_por_tablero(partidas)
    tableros_ordenados = dict(
        sorted(mejores.items(), key=lambda x: (x[0].filas, x[0].columnas))
    )
    for tablero_item, mejor_tiempo in tableros_ordenados.items():
        print(
            f"En el tablero {tablero_item.filas}x{tablero_item.columnas} "
            f"el mejor tiempo es de {mejor_tiempo[0]} "
            f"con {mejor_tiempo[1]} segundos."
        )

def test_partidas_por_mes(partidas: list[Partida], jugador: Optional[str] = None)-> None:
    print("TEST partidas_por_mes")
    print(f"Las partidas por mes del jugador {jugador} son:")
    mes_partidas = dict(
        sorted(
            partidas_por_mes(partidas, jugador).items(),
            key=lambda x: x[0],
        )
    )
    for mes, cantidad in mes_partidas.items():
        print(f"{mes}: {cantidad}")

if __name__ == "__main__":
    partidas = lee_partidas("./data/partidas.csv")
    test_lee_partidas(partidas)
    test_ranking(partidas,"FACIL",5)
    test_jugador_con_mas_victorias(partidas)
    test_mejor_tiempo_por_tablero(partidas)
    test_partidas_por_mes(partidas,None)
