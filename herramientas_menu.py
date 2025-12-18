def cartas_activas_coleccion(jugador_actual):
    cartas_activas_coleccion = []
    for carta in jugador_actual.coleccion:
        if carta.vida_actual > 0:
            cartas_activas_coleccion.append(carta)
    return cartas_activas_coleccion
