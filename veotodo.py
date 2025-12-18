def veo(jugador_actual,IA_p):
    
    print("=== INFORMACIÓN COMPLETA DE LA PARTIDA ===")
    print(f"Jugador: {jugador_actual.nombre}")
    print(f"Oro: {jugador_actual.oro}")
    print(f"Ronda: {jugador_actual.ronda_actual}")

    nombres_mazo = []
    for carta in jugador_actual.cartas:
        nombres_mazo.append(carta.nombre)
    print("Mazo:", nombres_mazo)

    nombres_coleccion = []
    for carta in jugador_actual.coleccion:
        nombres_coleccion.append(carta.nombre)
    print("Colección:", nombres_coleccion)

    nombres_cementerio = []
    for carta in jugador_actual.cartas_eliminadas:
        nombres_cementerio.append(carta.nombre)
    print("Cementerio:", nombres_cementerio)

    print("--- IA ---")
    print(f"Nombre: {IA_p.nombre}")
    print(f"Vida: {IA_p.vida_actual}/{IA_p.vida_max}")
    print(f"Ataque: {IA_p.ataque}, Velocidad: {IA_p.velocidad}")
    print(f"Prob. Especial: {IA_p.probabilidad_especial}")
    input("Presiona Enter para volver al menú.")
