import parametros
from abc import ABC, abstractmethod
from random import random
from random import choice


class Carta(ABC):
    def __init__(self, nombre):
        self.nombre = nombre
        self._vida_max = 0
        self._vida_actual = 0
        self.tipo = ""
        self.mult_de_defensa = 0
        self.precio = 0
        self.probabilidad_especial = 0
        self.rebelde = 0

    @property
    def vida_max(self):
        return self._vida_max
    
    @vida_max.setter
    def vida_max(self, vida):
        self._vida_max = max(0, vida)

    @property
    def vida_actual(self):
        return self._vida_actual
    
    @vida_actual.setter
    def vida_actual(self, vida):
        self._vida_actual = max(0, min(vida, self.vida_max))

    def cargar_carta(self):
        with open(parametros.RUTAS_CARTAS, "r", encoding="utf-8") as archivo_cartas:
            lineas = archivo_cartas.readlines()
            for linea in lineas[1:]:
                datos = linea.strip().split(",")
                if datos[0] == self.nombre:
                    self.vida_max = int(datos[2])
                    self.vida_actual = self.vida_max
                    self.tipo = datos[1]
                    self.mult_de_defensa = float(datos[3])
                    self.precio = int(datos[4])
                    self.probabilidad_especial = float(datos[5])
                    if self.tipo == "tropa":
                        self.ataque = int(datos[6])
                        self.mult_ataque = float(datos[7])
                    break
    def __str__(self):
        return f"{self.nombre} ({self.tipo}): {self.vida_actual}/{self.vida_max} HP , "
    
    def recibir_daño(self,daño):
        daño_ia = daño * self.mult_de_defensa
        print(f"La carta sufre un daño de {round(daño_ia)}")
        if self.vida_actual > 0:
            vida = round(self.vida_actual - daño_ia)
            if vida <= 0:
                self.vida_actual = 0
            elif vida > 0:
                self.vida_actual = vida
        else:
            self.vida_actual = 0
        return daño_ia
    @abstractmethod
    def presentarse(self):
        pass
    @abstractmethod
    def usar_habilidad_especial(self):
        pass

class CartaTropa(Carta):
    def __init__(self,nombre):
        super().__init__(nombre)
        self.ataque = 0
        self.mult_ataque = 0
        self.contador_ataques = 0
        self.acumulativo = False
        self.cargar_carta()
    def atacar(self):
        daño_calculado = round(self.ataque * self.mult_ataque)
        self.contador_ataques += 1
        print(f"Atacando a la IA con un daño de {daño_calculado}")
        return daño_calculado
    def presentarse(self):
        return f"{super().__str__()}Ataque: {self.ataque}"

class Duendes(CartaTropa):
    def __init__(self):
        super().__init__("Duendes")
    def usar_habilidad_especial(self, jugador):
        print("Los duendes atacan!")
        oro = self.atacar()
        if random() < self.probabilidad_especial:
            print("Los duendes usan su habilidad especial")
            jugador.oro += oro
        return oro
    
class Peppa(CartaTropa):
    def __init__(self):
        super().__init__("P.E.P.P.A.")
    def usar_habilidad_especial(self):
        print("Peppa ataca!")
        daño = self.atacar()
        if random() < self.probabilidad_especial:
            print("PEPPA usa su habilidad especial")
            vida_extra = round(self.vida_max * parametros.CURE_PEPPA)
            vida_regenerada = self.vida_actual + vida_extra
            self.vida_actual = min(vida_regenerada, self.vida_max)
            return self.atacar()
        return daño
        
class Montapatos(CartaTropa):
    def __init__(self):
        super().__init__("Montapatos")
    def usar_habilidad_especial(self):
        print("Se invoca a Montapatos...")
        daño = self.atacar()
        if random() < self.probabilidad_especial:
            return self.atacar()
        return daño
    
class Antimuros_IngUC(CartaTropa):
    def __init__(self):
        super().__init__("Antimuros IngUC")
    def usar_habilidad_especial(self):
        daño = self.atacar()
        print("Se invoca habilidad especial de Antimuros IngUC...")
        if random() < self.probabilidad_especial:
            return self.atacar()
        return daño

class Caballero(CartaTropa):
    def __init__(self):
        super().__init__("Caballero")
    def usar_habilidad_especial(self,jugador):
        daño = self.atacar()
        print("Se invoca la habilidad especial del caballero :D")
        if random() < self.probabilidad_especial:
            for tropa in jugador.cartas:
                tropa.mult_de_defensa = tropa.mult_de_defensa * (1 + parametros.DEF_CAB)
            return self.atacar()
        return daño

class MaldecidorDuende(CartaTropa):
    def __init__(self):
        super().__init__("Maldecidor Duende")
    def usar_habilidad_especial(self, jugador):
        daño = self.atacar()
        if random() < self.probabilidad_especial:
            print("Se usa la habilidad especial del maldecidor duende")
            self.atacar()
            print(f"Primer ataque de {self.ataque} del maldecidor duende")
            self.ataque = jugador.recibir_daño // 2
            print(f"Segundo ataque de {self.ataque} del maldecidor duende")
            return self.atacar()
        return daño
    
class EscuadronDeEsqueletos(CartaTropa):
    def __init__(self):
        super().__init__("Escuadron de Esqueletos")
    def usar_habilidad_especial(self):
        print("Llegan los escuadrones atacan con su habilidad especial!!")
        daño = self.atacar()
        if random() < self.probabilidad_especial:
            if random() < parametros.PROB_LARRY_GOD:
                return self.atacar() * 5
            if random() < parametros.PROB_LARRY_MID:
                self.vida_actual = 0
        return daño

class Barbaros(CartaTropa):
    def __init__(self):
        super().__init__("Barbaros")
    def usar_habilidad_especial(self):
        print("Llegan los barbaros a atacar con su habilidad especial...")
        daño = self.atacar()
        if random() < self.probabilidad_especial:
            if self.vida_actual > 0:
                if random() < parametros.PROB_BARB:
                    self.ataque = round(self.ataque * (1 + parametros.POWER_UP_BARB))
                    print(f"¡Los Barbaros aumentan su ataque permanentemente a {self.ataque}!")
        return daño

class EspirituIgneo(CartaTropa):
    def __init__(self):
        super().__init__("Espíritu Ígneo")
    def usar_habilidad_especial(self):
        print(f"Se usa el Espiritu Igneo con un ataque de {self.ataque}")
        daño = self.atacar()
        if random() < self.probabilidad_especial:
            if random() < parametros.PROB_FIRE:
                print("Se usa habilidad especial de Espiritu Igneo")
                daño = 0 
                self.recibir_daño(daño) 
                return self.atacar()
        return daño

class Globo(CartaTropa):
    def __init__(self):
        super().__init__("Globo")
    def usar_habilidad_especial(self):
        print("El globo ataca!")
        if random() < self.probabilidad_especial:
            print("El globo usa su habilidad especial")
            if self.vida_actual == 0 and random() < parametros.PROB_GLOBO:
                print(f"¡El globo explota con un ataque de {self.ataque}!")
                return parametros.DANO_BOMBA
        return self.atacar()
   
class Estructura(Carta):
    def __init__(self,nombre):
        super().__init__(nombre)
        self.mult_de_defensa = 0
        self.viva = True
        self.cargar_carta()
    def presentarse(self):
        return f"{super().__str__()}Multiplicador de defensa: {self.mult_de_defensa}"

class Cañon(Estructura):
    def __init__(self):
        super().__init__("Cañón")
    def usar_habilidad_especial(self, daño_ia, jugador=None, 
                                ia_atacante=None, primero=False, gano_ronda=False):
        print("El cañón recibe daño de la IA >:C")
        if random() < self.probabilidad_especial and ia_atacante:
            print("El cañon usa su habilidad especial")
            ia_atacante.mult_defensa = ia_atacante.mult_defensa * (1 - parametros.CANNON_ABILITY)
            return super().recibir_daño(daño_ia)
        return super().recibir_daño(daño_ia)
    
class TorreDIE(Estructura):
    def __init__(self):
        super().__init__("Torre DIE")
    def usar_habilidad_especial(self, daño_ia, jugador=None, 
                                ia_atacante=None, primero=False, gano_ronda=False):
        print("La Torre DIE recibe daño de la IA >:C")
        if random() < self.probabilidad_especial and primero:
            if random() < parametros.DIE_PROB:
                print("La Torre DIE usa su habilidad especial...")
                print("La IA se electrocuta >:D")
                daño_ia = 0
        return super().recibir_daño(daño_ia)    
class RecolectorDeAgua(Estructura):
    def __init__(self):
        super().__init__("Recolector de Agua")
    def usar_habilidad_especial(self, daño_ia, jugador=None, 
                                ia_atacante=None, primero=False, gano_ronda=False):
        print("El Recolecto de Agua recibe daño de la IA >:C")
        super().recibir_daño(daño_ia)
        if random() < self.probabilidad_especial and self.vida_actual == 0:
            if jugador:  
                if not primero:
                    print("La IA atacó primero, se invoca una tropa!")
                    tropa_nueva = choice(jugador.cartas)
                    print(f"El Recolector de Agua invoca a {tropa_nueva.nombre}")
                    return tropa_nueva
                if primero and gano_ronda:
                    print("El jugador ganó la ronda, el Recolector de Agua invoca tropa")
                    tropa_nueva = choice(jugador.cartas)
                    print(f"El Recolector de Agua invoca a {tropa_nueva.nombre}")
                    return tropa_nueva
        return None 
class Horno(Estructura):
    def __init__(self):
        super().__init__("Horno")
    def usar_habilidad_especial(self, daño_ia, jugador=None,
                                 ia_atacante=None, primero=False, gano_ronda=False):
        print("El Horno recibe daño de la IA >:C")
        self.recibir_daño(daño_ia)
        if random() < self.probabilidad_especial:
            if self.vida_actual == 0:
                print("El horno usa su habilidad especial")
                print("El horno invoca un Espíritu Ígneo")
                espiritu = EspirituIgneo()
                daño_espiritu = espiritu.atacar()
                if ia_atacante:
                    ia_atacante.recibir_daño(daño_espiritu)
                return espiritu
            
class Lapida(Estructura):
    def __init__(self):
        super().__init__("Lápida")
    def usar_habilidad_especial(self, daño_ia, jugador=None, 
                                ia_atacante=None, primero=False, gano_ronda=False):
        print("La lapida recibe daño de la IA >:C")
        if random() < self.probabilidad_especial:
            if random () < parametros.PROB_LAPIDA:
                print("La lapida usa su habilidad especial")
                daño_ia = 0
                return super().recibir_daño(daño_ia)    
        return super().recibir_daño(daño_ia)
    
class CuartelDeBarbaros(Estructura):
    def __init__(self):
        super().__init__("Cuartel de Bárbaros")
    def usar_habilidad_especial(self, daño_ia, jugador=None, 
                                ia_atacante=None, primero=False, gano_ronda=False):
        print("El cuartel de barbaros recibe daño de la IA >:C")
        self.recibir_daño(daño_ia)
        if random() < self.probabilidad_especial:
            if self.vida_actual == 0:
                print("El cuartel de barbaros cae y los barbaros atacan!!")
                barbaros = Barbaros()
                daño_barbaros = barbaros.atacar()
                if ia_atacante:
                    ia_atacante.recibir_daño(daño_barbaros)
                return barbaros
            
class TorreBomba(Estructura): 
    def __init__(self):
        super().__init__("Torre Bomba")
    def usar_habilidad_especial(self, daño_ia, jugador=None, 
                                ia_atacante=None, primero=False, gano_ronda=False):
        print("La Torre Bomba recibe daño de la IA >:C")
        self.recibir_daño(daño_ia)
        if random() < self.probabilidad_especial:
            if self.vida_actual == 0:
                print("La torre bomba cae y deja una bomba!!")
                globo = Globo()
                daño_globo = globo.atacar()
                if ia_atacante:
                    ia_atacante.recibir_daño(daño_globo)
                return globo
            
class CuartelDeDuendes(Estructura):
    def __init__(self):
        super().__init__("Cuartel de Duendes")
    def usar_habilidad_especial(self, daño_ia, jugador=None, 
                                ia_atacante=None, primero=False, gano_ronda=False):
        print("El cuartel de duendes recibe daño de la IA >:C")
        super().recibir_daño(daño_ia)
        if self.vida_actual == 0 and random() < self.probabilidad_especial:
            print("El Cuartel de Duendes perece, los duendes atacan con furia")
            duendes = Duendes()
            daño_duendes = duendes.atacar()
            if ia_atacante:
                ia_atacante.recibir_daño(daño_duendes)
            return duendes
        
class Tropa_Estructura(CartaTropa,Estructura):
    def __init__(self,t, e):
        CartaTropa.__init__(self, t.nombre)
        Estructura.__init__(self, e.nombre)
        self.nombre = f"{t.nombre}-{e.nombre}"
        self.vida_max = e.vida_max + t.vida_max // 2
        self.vida_actual = self.vida_max
        self.ataque = t.ataque
        self.mult_ataque = t.mult_ataque
        self.mult_de_defensa = min(t.mult_de_defensa, e.mult_de_defensa)
        self.probabilidad_especial = ((t.probabilidad_especial +
                                        e.probabilidad_especial) / 2) * 1.1
        self.tropa_base = t
        self.estructura_base = e
    def usar_habilidad_especial(self, *args, **kwargs):
        print(f"Se usa la habilidad espcial combinada de {self.nombre}")
        efecto_tropa = self.tropa_base.usar_habilidad_especial(*args, **kwargs)
        efecto_estructura = self.estructura_base.usar_habilidad_especial(*args, **kwargs)
        return efecto_tropa, efecto_estructura
    def presentarse(self):
        return f"{super().__str__()}Ataque: {self.ataque}, Defensa: {self.mult_de_defensa}"
