def guardar_partida(jugador_actual, IA_p, nombre_archivo, dificultad):
    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        archivo.write(dificultad + "\n" )
        archivo.write(f"{jugador_actual.nombre}\n")
        archivo.write(f"{jugador_actual.oro}\n")
        archivo.write(f"{jugador_actual.ronda_actual}\n")

        nombres_cartas_mazo = []
        for carta in jugador_actual.cartas:
            nombres_cartas_mazo.append(carta.nombre)
        cadena_mazo = ",".join(nombres_cartas_mazo)
        archivo.write(cadena_mazo + "\n")

        nombres_cartas_coleccion = []
        for carta in jugador_actual.coleccion:
            nombres_cartas_coleccion.append(carta.nombre)
        cadena_coleccion = ",".join(nombres_cartas_coleccion)
        archivo.write(cadena_coleccion + "\n")

        nombres_cartas_eliminadas = []
        for carta in jugador_actual.cartas_eliminadas:
            nombres_cartas_eliminadas.append(carta.nombre)
        cadena_eliminadas = ",".join(nombres_cartas_eliminadas)
        
        archivo.write(cadena_eliminadas + "\n")
        archivo.write(f"{IA_p.nombre}\n")
        archivo.write(f"{IA_p.vida_actual}\n")
        archivo.write(f"{IA_p.vida_max}\n")
        archivo.write(f"{IA_p.ataque}\n")
        archivo.write(f"{IA_p.probabilidad_especial}\n")
        archivo.write(f"{IA_p.velocidad}\n")
    print("Partida guardada con exito.")