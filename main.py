import sys
from combate import Combate
import parametros as para
from herramientas import IA_partida_actual
from jugador import Jugador
import cartas
import herramientas_menu as hm
import guardar_partida as gp
from veotodo import veo
import cargar_partida as cp
from seleccionar import seleccionar_cartas_al_azar
from crear_ins_ia import crear_instancia_ia


def main():
    print(f"¡Camarada {nombre_jugador}! Bienvenido a la Batalla.")
    print(f"Primero selecciona tus cartas:")
    opcion = ""
    mazo = []
    coleccion = []
    while opcion != "0":
        print("-------------------------------------")
        print("         SELECCIÓN INICIAL")
        print("-------------------------------------")
        print("[1]  Montapatos .....................")
        print("[2]  Caballero ......................")
        print("[3]  Cañón ..........................")
        print("[4]  P.E.P.P.A. .....................")
        print("[5]  Cuartel de Duendes .............")
        print("-------------------------------------")
        print("Si desea terminar su selección, escoja:")
        print("[X] Continuar al Menú Principal ....")
        print("[0] Salir del Juego ................")
        print("-------------------------------------")
        print("Seleccione como minimo 1 carta para su mazo:")
        opcion = input("Ingrese una opción de cartas (1-5): ")
        if opcion == "1":
            if len(mazo) < 5:
                carta = cartas.Montapatos()
                mazo.append(carta)
                coleccion.append(carta)
                print("Carta Montapatos agregada a tu mazo.")
            else:
                print("No puedes agregar más de 5 cartas.")
        elif opcion == "2":
            if len(mazo) < 5:
                carta = cartas.Caballero()
                mazo.append(carta)
                coleccion.append(carta)
                print("Carta Caballero agregada a tu mazo.")
            else:
                print("No puedes agregar más de 5 cartas.")
        elif opcion == "3":
            if len(mazo) < 5:
                carta = cartas.Cañon()
                mazo.append(carta)
                coleccion.append(carta)
                print("Carta Cañón agregada a tu mazo.")
            else:
                print("No puedes agregar más de 5 cartas.")
        elif opcion == "4":
            if len(mazo) < 5:
                carta = cartas.Peppa()
                mazo.append(carta)
                coleccion.append(carta)
                print("Carta P.E.P.P.A. agregada a tu mazo.")
            else:
                print("No puedes agregar más de 5 cartas.")
        elif opcion == "5":
            if len(mazo) < 5:
                carta = cartas.CuartelDeDuendes()
                mazo.append(carta)
                coleccion.append(carta)
                print("Carta Cuartel de Duendes agregada a tu mazo.")
            else:
                print("No puedes agregar más de 5 cartas.")
        elif opcion.lower() == "x":
            if len(mazo) == 0:
                print("Debes seleccionar al menos una carta para continuar.")
            else:
                print("Mazo finalizado. Continuando al Menú Principal...")
                jugador_actual = Jugador(nombre_jugador, mazo, coleccion)
                if dificultad == "facil":
                    jugador_actual.oro = para.DINERO_INICIAL_FACIL
                elif dificultad == "normal":
                    jugador_actual.oro = para.DINERO_INICIAL_NORMAL
                else:
                    jugador_actual.oro = para.DINERO_INICIAL_DIFICIL
                return MenuPrincipal(jugador_actual,
                                      None, IA_p, nombre_ia, dificultad)
            print("Saliendo del Juego...")
            MenuPrincipal(jugador_actual, )
        else:
            print("Opción inválida, intente de nuevo.") 

def MenuPrincipal(jugador_actual, 
                  cartas_disponibles, IA_p, nombre_ia, dificultad):
    print("-------------------------------------")
    print("         MENÚ PRINCIPAL")
    print("-------------------------------------")
    print(f"Dinero disponible: {jugador_actual.oro} LC (Liz Coins)")
    print(f"Ronda actual: {jugador_actual.ronda_actual}") 
    print(f"IA actual: {nombre_ia} (vida: {IA_p.vida_actual})")
    print()
    print("[1]  Entrar en Combate ..........")
    print("[2]  Inventario (Gestionar Mazo) ")
    print("[3]  Tienda .....................")
    print("[4]  Ver información de mis cartas")
    print("[5]  Espiar a la IA...............")
    print("[6]  Salir del Juego .............")
    print("----------------------------------")
    print("[0] Guardar partida")
    opcion = input("Indique su opción (1-6): ")
    if opcion.lower() == "veotodo":
        veo(jugador_actual,IA_p)
    if opcion == "1":
        print("Iniciando el juego...")
        if IA_p:
            print(f"Lucharas contra {IA_p.nombre}")
            combate_actual = Combate(jugador_actual, IA_p)
            combate_actual.iniciar_ronda()
            if combate_actual.resumen_ronda() == 0:
                print("Saliendo del Juego...")
                sys.exit(0)
        else:
            print("Error: No se pudo crear la instancia de la IA")
            MenuPrincipal(jugador_actual,
                          cartas_disponibles,IA_p, nombre_ia, dificultad)
        jugador_actual.ronda_actual += 1
        MenuPrincipal(jugador_actual, 
                      cartas_disponibles, IA_p, nombre_ia, dificultad)
    elif opcion == "2":
        print("Entrando al inventario...")
        print()
        print("Tu mazo actual es:")
        for carta in jugador_actual.cartas:
            print(carta.nombre)
        print()
        print("Tu coleccion de cartas es:")
        for carta in jugador_actual.coleccion:
            print(carta.nombre)
        print()
        print("Opciones para gestionar tu mazo:")
        print("[1]...Seleccionar hasta cinco cartas activas para la próx.ronda")
        print("[2].. salir a menu principal")
        print()
        opcion = input("Indique su opción (1): ")
        if opcion == "1":
            print("Cartas activas para escoger (vida actual > 0):")
            cartas = hm.cartas_activas_coleccion(jugador_actual)
            for indice, carta in enumerate(cartas):
                print(f"[{indice}] {carta.nombre}")
            print("[X] Terminar")
            cartas_activas = []
            while len(cartas_activas) < 5:
                opcion = input(f"Selecciona carta ({len(cartas_activas)}/5) o X para terminar:")
                if opcion.lower() == "x":
                    break
                elif 0 <= int(opcion) < len(cartas):
                    carta = cartas[int(opcion)]
                    if carta not in cartas_activas:
                        cartas_activas.append(carta)
                        print(f"{carta.nombre} agregada")
                else:
                    print("Opción inválida")
            print(f"Se cambio tu mazo para la ronda {jugador_actual.ronda_actual + 1}")
            jugador_actual.cartas = cartas_activas
        elif opcion == "2":
            MenuPrincipal(jugador_actual, cartas_disponibles, IA_p, nombre_ia, dificultad)
        else:
            print("error volviendo al menu")
            MenuPrincipal(jugador_actual, cartas_disponibles, IA_p, nombre_ia, dificultad)
    elif opcion == "3":
        print("Entrando a la tienda...")
        menutienda(jugador_actual, cartas_disponibles)
    elif opcion == "4":
        print("Ver información de mis cartas...")
        print("Tu mazo contiene las siguientes cartas:")
        mazo = jugador_actual.cartas
        for carta in mazo:
            vida_real = carta.vida_actual
            if IA_p.nombre == "DeepSheep" and IA_p.ilusion_ia:
                vida_maxima = 0
                for carta in jugador_actual.cartas:
                    if carta.vida_actual > vida_maxima:
                        vida_maxima = carta.vida_actual
                carta.vida_actual = vida_maxima
            print(carta.presentarse())
            carta.vida_actual = vida_real
        input("Si deseas volver presiona cualquier tecla: ")
        MenuPrincipal(jugador_actual, cartas_disponibles, IA_p, nombre_ia, dificultad) 
    elif opcion == "5":
        print("Espiando a la IA...")
        if IA_p:
            print(f"IA actual: {IA_p.nombre} (vida: {IA_p.vida_actual}/{IA_p.vida_max})")
            print(f"Ataque: {IA_p.ataque}, Velocidad: {IA_p.velocidad}")
        else:
            print("Error: No se pudo cargar la información de la IA")
        input("Si deseas volver presiona cualquier tecla: ")
        MenuPrincipal(jugador_actual, cartas_disponibles, IA_p, nombre_ia, dificultad)
    elif opcion == "6":
        print("Saliendo del Juego...")
        sys.exit(0)
    elif opcion == "0":
        nombre_archivo = f"partida_{jugador_actual.nombre}.txt"
        gp.guardar_partida(jugador_actual, IA_p, nombre_archivo, dificultad)
        MenuPrincipal(jugador_actual, cartas_disponibles, IA_p, nombre_ia, dificultad)
    else:
        print("Opción inválida, intente de nuevo.")
        MenuPrincipal(jugador_actual, cartas_disponibles, IA_p, nombre_ia, dificultad)

def menutienda(jugador_actual, cartas_disponibles):
    print("-------------------------------------")
    print("              TIENDA                 ")
    print("-------------------------------------")
    print(f"Dinero disponible: {jugador_actual.oro} LC (Liz Coins)")
    print("Cartas disponibles para comprar:")
    if cartas_disponibles is None:
        cartas_disponibles = seleccionar_cartas_al_azar()
    contador_disponibles = 1
    for carta in cartas_disponibles:
        print(f"[{contador_disponibles}] {carta.nombre}...{carta.precio} LC")
        contador_disponibles += 1
    print()
    print(f"[4]  Curar carta (costo {para.COSTO_CURAR} LC)")
    print("[5]  Revivir carta del cementerio ")
    print("[6]  Reroll catalogo (costo 3 LC) ")
    print("[7]  Taller (combinar cartas) ")
    print("[8]  Volver al Menú Principal ")
    opcion = input("Indique su opción (1-8): ")
    if opcion in ["1", "2", "3"]:
        indice_carta = int(opcion) - 1
        if 0 <= indice_carta < len(cartas_disponibles):
            carta_seleccionada = cartas_disponibles[indice_carta]
            if jugador_actual.oro >= carta_seleccionada.precio:
                jugador_actual.oro -= carta_seleccionada.precio
                jugador_actual.coleccion.append(carta_seleccionada)
                print(f"Has comprado la carta {carta_seleccionada.nombre}.")
            else:
                print("No tienes suficiente dinero para comprar esta carta.")
        else:
            print("Opción invalida")
        menutienda(jugador_actual, cartas_disponibles)
    elif opcion == "4":
        print("Cartas dañádas:")
        cartas_dañadas = []
        for carta_dañada in jugador_actual.coleccion:
            if carta_dañada.vida_actual < carta_dañada.vida_max:
                print(f"{carta_dañada.presentarse()}")
                cartas_dañadas.append(carta_dañada)
        if len(cartas_dañadas) != 0:
            i_carta = 0
            for carta in cartas_dañadas:
                print("Opciones para curar...")
                print(f"[{i_carta}] {carta.nombre}")
                i_carta += 1
            opcion = int(input("Ingrese la opcion: "))
            if 0 <= opcion < len(cartas_dañadas):
                carta_encontrada = cartas_dañadas[opcion]
                if jugador_actual.oro >= para.COSTO_CURAR:
                    jugador_actual.oro -= para.COSTO_CURAR
                    carta_encontrada.vida_actual = carta_encontrada.vida_max
                    print("Curando carta...")
                    print(f"La carta {carta_encontrada.nombre} ha sido curada.")
                else:
                    print("No tienes suficiente dinero para curar la carta.")
            else:
                print("No se encontró una carta dañada con ese nombre.")
        else:
            print("No tienes cartas dañadas para curar.")
        menutienda(jugador_actual, cartas_disponibles)
    elif opcion == "5":
        print("Revivir carta del cementerio...")
        for carta_eliminada in jugador_actual.cartas_eliminadas:
            print(f"{carta_eliminada.presentarse}")
        nombre_carta = input("Ingrese el nombre de la carta que quiere recuperar")
        carta_encontrada = None
        for carta in jugador_actual.cartas_eliminadas:
            if carta.nombre.lower() == nombre_carta.lower():
                carta_encontrada = carta
                break
        if carta_encontrada:
            if jugador_actual.oro >= para.COSTO_REVIVIR:
                jugador_actual.oro -= para.COSTO_REVIVIR
                carta_encontrada.vida_actual = carta_encontrada.vida_max
                jugador_actual.coleccion.append(carta_encontrada)
                jugador_actual.cartas_eliminadas.remove(carta_encontrada)
                print(f"La carta {carta_encontrada.nombre} ha sido revivida.")
            else:
                print("No tienes suficiente dinero para revivir la carta.")
        else:
            print("No se encontró una carta eliminada con ese nombre.")
        menutienda(jugador_actual, cartas_disponibles) 
    elif opcion == "6":
        print("Reroll catalogo...")
        if jugador_actual.oro >= 3:
            jugador_actual.oro -= 3
            print("Catálogo actualizado!")
            cartas_disponibles = seleccionar_cartas_al_azar()
        else:
            print("No tienes suficiente dinero para el reroll.")
        menutienda(jugador_actual, cartas_disponibles)    
    elif opcion == "7":
        print("Entrando al taller...")
        submenu_taller(jugador_actual, cartas_disponibles)    
    elif opcion == "8":
        print("Volviendo al Menú Principal...")
        MenuPrincipal(jugador_actual, 
                      cartas_disponibles, IA_p, nombre_ia, dificultad)    
    else:
        print("Opcion erronea, intente otra vez")
        menutienda(jugador_actual, cartas_disponibles) 
def submenu_taller(jugador_actual, cartas_disponibles):
    print("-------------------------------------")
    print("              TALLER                 ")
    print("-------------------------------------")
    print(f"Recetas disponibles para combinar:")
    print()
    print("[1] Montapatos + Cañón")
    print("[2] Caballero + Torre DIE")
    print("[3] Maldecidor duende + Recolector de Agua")
    print()
    print("[4] Volver al Menú Tienda")
    opcion = input("Indique su opción (1-4): ")
    if opcion in ["1", "2", "3"]:
        print("Combinando cartas...")
        clase_tropa = para.RECETA[opcion][0]
        clase_estructura = para.RECETA[opcion][1]
        tropa = None
        estructura = None
        for carta in jugador_actual.cartas:
            if isinstance(carta, clase_tropa):
                tropa = carta
            elif isinstance(carta, clase_estructura):
                estructura = carta
        if tropa and estructura:
            if jugador_actual.oro >= para.COSTO_COMBINACION:
                jugador_actual.cartas.remove(tropa)
                jugador_actual.cartas.remove(estructura)
                jugador_actual.coleccion.remove(tropa)
                jugador_actual.coleccion.remove(estructura)
                carta_mixta = cartas.Tropa_Estructura(tropa, estructura)
                jugador_actual.coleccion.append(carta_mixta)
                print(f"Carta combinada => {carta_mixta.nombre}!")
                print(carta_mixta.presentarse())
                jugador_actual.oro -= para.COSTO_COMBINACION
            else:
                print("No tienes oro para combinar cartas.")
        else:
            print("No tienes ambas cartas para esta receta.")
        submenu_taller(jugador_actual, cartas_disponibles)
        submenu_taller(jugador_actual, cartas_disponibles)   
    elif opcion == "4":
        print("Volviendo al Menu Tienda...")
        menutienda(jugador_actual, cartas_disponibles)    
    else:
        print("ERROR :( intente de nuevo.")
        submenu_taller(jugador_actual, cartas_disponibles)

if __name__ == "__main__":
    if len(sys.argv) == 3:  
        dificultad = sys.argv[1].lower()
        nombre_jugador = sys.argv[2]
        lista_dificultades = ["facil", "normal", "dificil"]

        if dificultad not in lista_dificultades:
            print(f"Dificultad no válida. Elige entre: {', '.join(lista_dificultades)}")
            sys.exit(1)
        info_ia = IA_partida_actual(dificultad)
        nombre_ia = info_ia[0]
        vidamax_ia = int(info_ia[1])
        ataque_ia = int(info_ia[2])
        prob_especial_ia = float(info_ia[-2])
        velocidad_ia = float(info_ia[-1])
        IA_p = crear_instancia_ia(nombre_ia)
        IA_p.vida_max = vidamax_ia
        IA_p.vida_actual = vidamax_ia
        IA_p.ataque = ataque_ia
        IA_p.probabilidad_especial = prob_especial_ia
        IA_p.velocidad = velocidad_ia
        IA_p.multiplicador_defensa = 1.0 
        IA_p.multiplicador_ataque = 1.0  
        main()
    elif len(sys.argv) == 2:  
        archivo_guardado = sys.argv[1]
        jugador_actual, IA_p, dificultad = cp.cargar_partida(archivo_guardado)
        if jugador_actual:
            nombre_ia = IA_p.nombre
            MenuPrincipal(jugador_actual, None,
                           IA_p, nombre_ia, dificultad)
        else:
            print("No se pudo cargar la partida.")
            sys.exit(1)
    else:
        print("Si inicia una partida nueva:")
        print("  python main.py <dificultad> <nombre_jugador>")
        print("Si cargar partida existente:")
        print("  python main.py <archivo_guardado>")
        sys.exit(1)