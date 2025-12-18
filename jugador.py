import cartas as c



class Jugador:
    def __init__(self, nombre, cartas, coleccion):
        self.nombre = nombre
        self.cartas = cartas
        self.coleccion = coleccion
        self.oro = 0
        self.contador_ataques = 0
        self.cartas_eliminadas = []
        self.ronda_actual = 0

    def atacar(self, ia):
        daño_total = 0
        cartas_removidas = []
        for carta in self.cartas:
            if carta.rebelde != 0:
                print("Rebelion de cartas...")
                continue
            if isinstance(carta, (c.CartaTropa,
                                   c.Tropa_Estructura)) and carta.vida_actual > 0:
                if carta.nombre == "Antimuros IngUC":
                    daño = carta.usar_habilidad_especial()
                    cartas_removidas.append(carta)
                    self.cartas.remove(carta)
                elif carta.nombre == "Maldecidor Duende":
                    daño = carta.usar_habilidad_especial(self)
                elif carta.nombre == "Caballero":
                    daño = carta.usar_habilidad_especial(self)
                elif carta.nombre == "Duendes":
                    daño = carta.usar_habilidad_especial(self)
                else:
                    daño = carta.usar_habilidad_especial()
                ia.recibir_daño(daño,carta.tipo)
                daño_total += daño
        self.cartas_eliminadas = cartas_removidas
        return daño_total

    def recibir_daño(self, daño_ia, ia_atacante=None, primero=False, gano_ronda=False):
        estructuras_mixtas = []
        for carta in self.cartas:
            if carta.rebelde != 0:
                print("Rebelion de cartas...")
                continue
            if isinstance(carta, (c.Estructura, c.Tropa_Estructura)):
                if carta.vida_actual > 0:
                    estructuras_mixtas.append(carta)
        
        if estructuras_mixtas:
            daño_por_carta = daño_ia / len(estructuras_mixtas)
            for carta in estructuras_mixtas:
                tropa_invocada = carta.usar_habilidad_especial(daño_por_carta, jugador=self, 
                    ia_atacante=ia_atacante,primero=primero, 
                gano_ronda=gano_ronda)
            if isinstance(tropa_invocada, c.Carta):
                self.cartas.append(tropa_invocada)
        else:
            for carta in self.cartas:
                if carta.rebelde != 0:
                    print("Rebelion de cartas...")
                    continue
                if isinstance(carta, c.CartaTropa) and carta.vida_actual > 0:
                    carta.recibir_daño(daño_ia)
                    return
            print(f"{self.nombre}, no hay cartas con vida, nos DERROTARON :(")
                    
    def presentarse(self):
        print(f"Jugador: {self.nombre}")
        print(f"Peleas ganadas: {self.contador_ataques}")
        print("Cartas en coleccion:")
        for carta in self.coleccion:
            print(carta.presentarse())

