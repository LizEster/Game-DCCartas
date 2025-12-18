from jugador import Jugador
import cartas
from crear_ins_ia import crear_instancia_ia

def cargar_partida(nombre_archivo):
    archivo = open(nombre_archivo, "r", encoding="utf-8")
    lineas = [linea.strip() for linea in archivo.readlines()]
    archivo.close()
    if len(lineas) < 13:
        return None, None, None
    dificultad = lineas[0]
    nombre = lineas[1]
    oro = int(lineas[2])
    ronda = int(lineas[3])
    if lineas[4]:  
        nombres_mazo = lineas[4].split(",")
    else:
        nombres_mazo = []
    if lineas[5]:
        nombres_coleccion = lineas[5].split(",")
    else:
        nombres_coleccion = [] 
    if lineas[6]:
        nombres_eliminadas = lineas[6].split(",")
    else:
        nombres_eliminadas = []
    def crear_carta(nombre_carta):
        if nombre_carta == "Montapatos":
            return cartas.Montapatos()
        elif nombre_carta == "Caballero":
            return cartas.Caballero()
        elif nombre_carta == "Cañón":
            return cartas.Cañon()
        elif nombre_carta == "P.E.P.P.A.":
            return cartas.Peppa()
        elif nombre_carta == "Cuartel de Duendes":
            return cartas.CuartelDeDuendes()
        elif nombre_carta == "Torre Bomba":
            return cartas.TorreBomba()
        elif nombre_carta == "Antimuros IngUC":
            return cartas.Antimuros_IngUC()
        elif nombre_carta == "Maldecidor Duende":
            return cartas.MaldecidorDuende()
        elif nombre_carta == "Escuadron de Esqueletos":
            return cartas.EscuadronDeEsqueletos()
        elif nombre_carta == "Barbaros":
            return cartas.Barbaros()
        elif nombre_carta == "Espíritu Ígneo":
            return cartas.EspirituIgneo()
        elif nombre_carta == "Globo":
            return cartas.Globo()
        elif nombre_carta == "Torre DIE":
            return cartas.TorreDIE()
        elif nombre_carta == "Recolector de Agua":
            return cartas.RecolectorDeAgua()
        elif nombre_carta == "Horno":
            return cartas.Horno()
        elif nombre_carta == "Lápida":
            return cartas.Lapida()
        elif nombre_carta == "Cuartel de Bárbaros":
            return cartas.CuartelDeBarbaros()
        if "-" in nombre_carta:
            t, e = nombre_carta.split("-")
            tropa = crear_carta(t)
            estructura = crear_carta(e)
            return cartas.Tropa_Estructura(tropa, estructura)
        return None
    mazo = []
    for nombre_carta in nombres_mazo:
        carta = crear_carta(nombre_carta)
        if carta:
            mazo.append(carta)
    coleccion = []
    for nombre_carta in nombres_coleccion:
        carta = crear_carta(nombre_carta)
        if carta:
            coleccion.append(carta)
    cartas_eliminadas = []
    for nombre_carta in nombres_eliminadas:
        carta = crear_carta(nombre_carta)
        if carta:
            cartas_eliminadas.append(carta)
    jugador_actual = Jugador(nombre, mazo, coleccion)
    jugador_actual.oro = oro
    jugador_actual.ronda_actual = ronda
    jugador_actual.cartas_eliminadas = cartas_eliminadas
    nombre_ia = lineas[7]
    vida_actual = int(lineas[8])
    vida_max = int(lineas[9])
    ataque = int(lineas[10])
    prob = float(lineas[11])
    velocidad = float(lineas[12])
    IA_p = crear_instancia_ia(nombre_ia)
    IA_p.vida_actual = vida_actual
    IA_p.vida_max = vida_max
    IA_p.ataque = ataque
    IA_p.probabilidad_especial = prob
    IA_p.velocidad = velocidad
    IA_p.multiplicador_defensa = 1.0
    IA_p.multiplicador_ataque = 1.0
    return jugador_actual, IA_p, dificultad