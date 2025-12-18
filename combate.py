import random
import parametros

class Combate:
    def __init__(self, jugador, ia):
        self.jugador = jugador
        self.ia = ia
        
    def iniciar_ronda(self):
        print(f"____ RONDA {self.jugador.ronda_actual + 1} ____")
        velocidad_jugador = random.randint(1, 10) / 10
        velocidad_ia = self.ia.velocidad
        for carta in self.jugador.cartas:
            if carta.nombre == "Montapatos":
                velocidad_jugador = 1
        if velocidad_jugador >= velocidad_ia:
            print("El jugador ataca primero")
            self.jugador.atacar(self.ia)
            daño_ia = self.ia.usar_habilidad_especial(self.jugador)
            primero = True
        else:
            print("La IA ataca primero") 
            daño_ia = self.ia.usar_habilidad_especial(self.jugador)
            self.jugador.atacar(self.ia)
            primero = False
        gano_ronda = self.ia.vida_actual <= 0
        self.jugador.recibir_daño(daño_ia, ia_atacante=self.ia,
            primero = primero, gano_ronda = gano_ronda)
        self.resumen_ronda()

    def obtener_vida(self, carta, ia_actual=None):
        if ia_actual and ia_actual.nombre == "DeepSheep" and ia_actual.ilusion_ia:
            vida_maxima = 0
            for carta in self.cartas:
                if carta.vida_actual > vida_maxima:
                    vida_maxima = carta.vida_actual
            return vida_maxima
        else:
            return carta.vida_actual
        
    def resumen_ronda(self):
        print("[Resumen de ronda...]")
        if self.ia.vida_actual <= 0:
            print("¡GANASTE contra la IA!")
            self.jugador.oro += parametros.ORO_POR_VICTORIA
            if self.ia.nombre == "DeepSheep":
                self.ia.ilusion_ia = False
            return
        cartas_vivas = []
        for carta in self.jugador.cartas:
            if carta.rebelde > 0:
                carta.rebelde -= 1
            if round(carta.vida_actual) > 0:
                cartas_vivas.append(carta)
        if len(cartas_vivas) == 0:
            print("Derrota gano la IA :(")
            if self.ia.nombre == "DeepSheep":
                self.ia.ilusion_ia = False
            return 0
        print(f"Numero de cartas con vida: {len(cartas_vivas)}")
        print(f"Vida restante IA: {self.ia.vida_actual}")
        self.jugador.oro += parametros.ORO_POR_RONDA
        if self.ia.nombre == "DeepSheep":
            self.ia.ilusion_ia = False
         