import parametros
from abc import ABC, abstractmethod
from random import random, randint
import cartas
from herramientas import seleccionar_multiplicadores


class IA(ABC):
    def __init__(self, nombre):
        self._nombre = nombre
        self.vida_maxima = 0
        self.vida_actual = self.vida_maxima
        self.ataque = 0
        self.probabilidad_especial = 0
        self.mult_defensa = 1
        self.velocidad = 0

    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, nombre):
        self._nombre = nombre

    def atacar(self, jugador, primero=None):
        print("*** La IA ataca! ***")
        for carta in jugador.cartas:
            if carta.vida_actual > 0:
                multiplicadores = seleccionar_multiplicadores(carta.tipo, self)
                mult_atq = multiplicadores[0]
                daño_calculado = round(self.ataque * mult_atq)
                jugador.recibir_daño(daño_calculado, self)
                return daño_calculado

    def recibir_daño(self, daño, tipo_carta):
        multiplicadores = seleccionar_multiplicadores(tipo_carta, self)
        mult_def = multiplicadores[1]
        daño_jugador = max(0, daño * mult_def)
        if self.vida_actual > 0:
            vida_ia = round(self.vida_actual - daño_jugador)
            self.vida_actual = max(0, vida_ia)
        else:
            self.vida_actual = 0
        return daño_jugador
    
    @abstractmethod
    def usar_habilidad_especial(self):
        pass

class CatGPT(IA):
    def __init__(self):
        super().__init__("CatGPT")
    def usar_habilidad_especial(self, jugador=None):
        if random() < self.probabilidad_especial:
            print("Usando Habilidad especial del Gato IA")
            for carta in jugador.cartas:
                if carta.vida_actual > 0:
                    carta.mult_ataque = parametros.IA_CATGPT
                    carta.mult_defensa = parametros.IA_CATGPT
        return super().atacar(jugador)

class CowPilot(IA):
    def __init__(self):
        super().__init__("CowPilot")
    def usar_habilidad_especial(self, jugador):
        if random() < self.probabilidad_especial:
            print("Usando habilidad de Cowpilot")
            cartas_azar = []
            for carta in jugador.cartas:
                if randint(1,2) == 1:
                    cartas_azar.append(carta)
                    jugador.cartas.remove(carta)
                if len(cartas_azar) == 2:
                    break
            for carta in jugador.cartas:
                if randint(1,2) == 1:
                    for k in range(2):
                        jugador.cartas.append(carta)
                    break
        return super().atacar(jugador)

class Crok(IA):
    def __init__(self):
        super().__init__("Crok")
    def usar_habilidad_especial(self, jugador):
        if random() < self.probabilidad_especial:
            print("Crok intenciba la rebelion de las cartas pro humanos.")
            futuros_rebeldes = []
            for carta in jugador.cartas:
                if carta.vida_actual > 0 and carta.rebelde == 0:
                    if randint(1,2) == 1:   
                        futuros_rebeldes.append(carta)
                    if len(futuros_rebeldes) == 2:
                        break
            for carta in futuros_rebeldes:
                carta.rebelde = 3  
            print(f" {carta.nombre} se rebela y no atacará ni defenderá por 3 rondas.")
        return super().atacar(jugador)

class DeepSheep(IA):
    def __init__(self):
        super().__init__("DeepSheep")
        self.ilusion_ia = False
    def usar_habilidad_especial(self, jugador):
        if random() < self.probabilidad_especial:
            print("Activando Ilusion de DeepSheep")
            self.ilusion_ia = True
        return super().atacar(jugador)

class Gemibee(IA):
    def __init__(self):
        super().__init__("Gemibee")
        self.multiplicador_ataque_gemibee = 1.0
        self.multiplicador_defensa_gemibee = 1.0

    def usar_habilidad_especial(self, jugador):
        if random() < self.probabilidad_especial:
            print("Gemibee aplica sus confusos efectos sobre tus cartas")
            self.multiplicador_ataque_gemibee += 0.1
            self.multiplicador_defensa_gemibee += 0.1
        return super().atacar(jugador)
    
    def atacar(self, jugador, primero=None):
        print("*** La IA ataca! ***")
        for carta in jugador.cartas:
            if carta.vida_actual > 0:
                multiplicadores = seleccionar_multiplicadores(carta.tipo, self)
                mult_atq = multiplicadores[0]
                daño_base = self.ataque * mult_atq
                daño_calculado = round(daño_base * self.multiplicador_ataque_gemibee)
                jugador.recibir_daño(daño_calculado, self)
                return daño_calculado
            
    def recibir_daño(self, daño, tipo_carta):
        multiplicadores = seleccionar_multiplicadores(tipo_carta, self)
        mult_def = multiplicadores[1]
        daño_reducido = daño * mult_def / self.multiplicador_defensa_gemibee
        daño_jugador = max(0, daño_reducido)
        if self.vida_actual > 0:
            vida_ia = round(self.vida_actual - daño_jugador)
            self.vida_actual = max(0, vida_ia)
        else:
            self.vida_actual = 0
        return daño_jugador