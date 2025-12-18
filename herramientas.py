from random import randint 
import parametros

def IA_partida_actual(dificultad):
    IA_ronda_actual = None
    if dificultad == "facil":
        IAS_facil = []
        with open(parametros.RUTAS_IAS_FACIL, "r", encoding="utf-8") as archivo_cartas:
            lineas = archivo_cartas.readlines()
            for linea in lineas[1:]:
                datos = linea.strip().split(",")
                IAS_facil.append(datos)
            if len(IAS_facil) > 0:
                IA_ronda_actual = IAS_facil[randint(0, len(IAS_facil) - 1)]
    elif dificultad == "normal":
        IAS_normal = []
        with open(parametros.RUTAS_IAS_NORMAL, "r", encoding="utf-8") as archivo_cartas:
            lineas = archivo_cartas.readlines()
            for linea in lineas[1:]:
                datos = linea.strip().split(",")
                IAS_normal.append(datos)
            if len(IAS_normal) > 0:
                IA_ronda_actual = IAS_normal[randint(0, len(IAS_normal) - 1)]
    elif dificultad == "dificil":
        IAS_dificil = []
        with open(parametros.RUTAS_IAS_DIFICIL, "r", encoding="utf-8") as archivo_cartas:
            lineas = archivo_cartas.readlines()
            for linea in lineas[1:]:
                datos = linea.strip().split(",")
                IAS_dificil.append(datos)
            if len(IAS_dificil) > 0:
                IA_ronda_actual = IAS_dificil[randint(0, len(IAS_dificil) - 1)]
    return IA_ronda_actual

def seleccionar_multiplicadores(tipo_carta, ia):
    with open(parametros.RUTAS_MULTIPLICADORES, "r", encoding="utf-8") as archivo:
        lineas = archivo.readlines()
        for linea in lineas[1:]:
            datos = linea.strip().split(",")
            nombre_ia, tipo, mult_atq, mult_def = datos
            if nombre_ia == ia.nombre and tipo == tipo_carta:
                return float(mult_atq), float(mult_def)
    return 1, 1