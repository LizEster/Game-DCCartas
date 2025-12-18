import cartas
import parametros
from random import randint

def seleccionar_cartas_al_azar():
    
    cartas_disponibles = []
    carta_seleccionadas = []
    lista_cartas = []
    diccionario_cartas = {
        "Montapatos": cartas.Montapatos,
        "Caballero": cartas.Caballero, 
        "Cañón": cartas.Cañon,
        "P.E.P.P.A.": cartas.Peppa,
        "Cuartel de Duendes": cartas.CuartelDeDuendes,
        "Duendes": cartas.Duendes,
        "Antimuros IngUC": cartas.Antimuros_IngUC,
        "Maldecidor Duende": cartas.MaldecidorDuende,
        "Escuadron de Esqueletos": cartas.EscuadronDeEsqueletos,
        "Barbaros": cartas.Barbaros,
        "Espíritu Ígneo": cartas.EspirituIgneo,
        "Globo": cartas.Globo,
        "Torre DIE": cartas.TorreDIE,
        "Recolector de Agua": cartas.RecolectorDeAgua,
        "Horno": cartas.Horno,
        "Lápida": cartas.Lapida,
        "Cuartel de Bárbaros": cartas.CuartelDeBarbaros,
        "Torre Bomba": cartas.TorreBomba
    }
    with open(parametros.RUTAS_CARTAS, "r", encoding="utf-8") as archivo_cartas:
        lineas = archivo_cartas.readlines()
        for linea in lineas[1:]:
            datos = linea.strip().split(",")
            cartas_disponibles.append(datos[0])
    if len(cartas_disponibles) > 0:
        for carta in cartas_disponibles:
            if carta not in carta_seleccionadas:
                if randint(1, 18) >= 9:
                    carta_seleccionadas.append(carta)
        for indice in range(min(3, len(carta_seleccionadas))):
            if carta_seleccionadas[indice] in diccionario_cartas:
                clase_carta = diccionario_cartas.get(carta_seleccionadas[indice])
                instancia_carta = clase_carta()
                lista_cartas.append(instancia_carta)
    return lista_cartas