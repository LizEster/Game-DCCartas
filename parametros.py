
import os
import cartas


IA_CATGPT = 0.65
RECETA = {
            "1": (cartas.Montapatos, cartas.Cañon),
            "2": (cartas.Caballero, cartas.TorreDIE),
            "3": (cartas.MaldecidorDuende, cartas.RecolectorDeAgua)
        }
DATA_DIRECCION = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
RUTAS_CARTAS = os.path.join(DATA_DIRECCION, 'cartas.csv')
RUTAS_IAS_FACIL = os.path.join(DATA_DIRECCION, 'ias_facil.csv')
RUTAS_IAS_NORMAL = os.path.join(DATA_DIRECCION, 'ias_normal.csv')
RUTAS_IAS_DIFICIL = os.path.join(DATA_DIRECCION, 'ias_dificil.csv')
RUTAS_MULTIPLICADORES = os.path.join(DATA_DIRECCION, 'multiplicadores.csv')
DINERO_INICIAL_FACIL = 100
DINERO_INICIAL_NORMAL = 50
DINERO_INICIAL_DIFICIL = 25
ORO_POR_VICTORIA = 5
ORO_POR_RONDA = 5
COSTO_CURAR = 4
COSTO_REVIVIR = 2
COSTO_REROLL = 3
COSTO_COMBINACION = 5
MAX_CARTAS_MAZO = 5
CURE_PEPPA = 0.06
DEF_CAB = 0.15
CANNON_ABILITY = 20
DIE_PROB = 0.10
PROB_LAPIDA = 0.35
PROB_LARRY_GOD = 0.14
PROB_LARRY_MID = 0.25
PROB_BARB = 0.25
PROB_FIRE = 0.25
PROB_GLOBO = 0.42
DANO_BOMBA = 10
POWER_UP_BARB = 0.15

