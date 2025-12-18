# Tarea 2: DCCartas contra la DCCatástrofe🎴💥

## Consideraciones generales :octocat:
Se intento realizar lo pedido en el enunciado, pero por falta de tiempo quizas existan algun errores, ya que nos los pude debuguar al 100%,
sin embargo, logre la mayoria pedido en el enunciado, lo que me falto se puede ver con ma detalle en la siguiente seccion.

### Cosas implementadas y no implementadas :white_check_mark: :x:

#### Sección: 
##### ✅ Programación orientada 16 pts (8%)
-Se utilizo y aplico herencia en un contexto correcto de la tarea.
-Se utilizo  y aplico clases abstractas en un contexto correcto de la tarea.
-Se utilizo y aplico polimorfismo en un contexto correcto de la tarea.
-Se utilizo y aplico decoradores que definen properties en un contexto correcto de la tarea.
##### ✅ Preparación programa 13 pts (7%)
-El programa recibe correctamente la dificultad y el nombre del jugador como argumento por consola.
-El programa muestra correctamente la interfaz de Selección Inicial, y es consistente con la dificultad ingresada por el jugador.
-El jugador comienza con el Mazo escogido en la Selección Inicial.
-Se presenta en consola la IA enemiga para que el usuario pueda planificar su estrategia.
##### ✅ Entidades 76 pts (39%)
-La clase Carta está correctamente implementada, cumpliendo con todos los requisitos de modelado OOP, atributos y métodos (recibir daño, habilidad especial y presentarse).

-La Carta Tropa es implementada correctamente con modelado OOP y atributos adecuados. El método de ataque funciona bien y las habilidades especiales están completamente implementadas.

-Carta Estructura es modelada correctamente utilizando principios OOP. Las habilidades especiales de la estructura están implementadas.

-Carta Mixta: Las cartas mixtas están bien modeladas con OOP. La fusión de cartas hereda correctamente las habilidades y características de las cartas combinadas.

-Jugador: La clase Jugador está correctamente modelada con OOP, atributos bien definidos y todos los métodos implementados (atacar, recibir daño, presentarse).

-Inteligencia Artificial: Implementada correctamente con modelado OOP, atributos adecuados y todos los métodos funcionales, incluyendo ataque, recepción de daño y habilidades especiales.

##### 🟠 Flujo del programa 43 pts (22%)
-Menú Principal: Se muestran todas las opciones pedidas en el menú principal, cada opción lleva a su submenú correspondiente y al seleccionar 'Salir del juego', se imprime un mensaje para el usuario y se termina el programa. Falto hacer mas completo el la gestion en inventario.

-Menú Tienda: Se muestra toda la información pedida en el menú tienda, se muestran todas las cartas disponibles, al comprar una carta, se actualiza correctamente a el dinero indicado y se cumplen las reglas mínimas especificadas en el enunciado.

-Taller: Se muestran las combinaciones disponibles a partir de las cartas que tiene el jugador y se cumplen las reglas del Taller especificadas en el enunciado.

-Mecánica de Juego: Sigue las reglas básicas del combate y gestión de cartas, termina cuando ya no quedan cartas activas, pero falta mejorar el flujo cuando  hay una ilusion de "DeepSheep".

Robustez: Sistema resistente que maneja adecuadamente inputs inesperados, finalización del juego y carga/guardado de partidas.

##### 🟠 Combate 32 pts (16%)
-Cumple con turnos, resolucion de ronda, ataque jugador y  ataque ia. El daño no lo se porque no pude debuguear con tiempo.
##### ✅ Archivos 15 pts (8%)
-cumple lo pedido
##### ✅ Bonus 5 décimas
-Se implemento como pide el enunciado.



## Ejecución :computer:
El módulo principal de la tarea a ejecutar es  ```main.py```. Además se debe crear los siguientes archivos y directorios adicionales:
1. ```Herramientas.py``` en ```Tareas\T2>```
2. ```cartas.py``` en ```Tareas\T2>```
3. ```ia.py``` en ```Tareas\T2>```
4. ```jugador.py``` en ```Tareas\T2>```
5. ```combate.py``` en ```Tareas\T2>```
6. ```parametros.py``` en ```Tareas\T2>```
7. ```Herramientas_menu.py``` en ```Tareas\T2>```

## Librerías :books:
### Librerías externas utilizadas
La lista de librerías externas que utilicé fue la siguiente:

1. ```sys```: ```sys.argv``
2. ```random```: ```randint```
1. ```abc```: ```ABC``
3. ```os```: ```path```
4. ```sys```: ```sys.exit```

### Librerías propias
Por otro lado, los módulos que fueron creados fueron los siguientes:

1. ```herramientas```: Contiene a seleccionar_cartas_al_azar, crear_instancia_ia, IA_partida_actual
2. ```herramientas_menu```: Contiene a cartas_activas_coleccion
3. ```herramientas_menu```: Contiene constantes usadas en el programa

## Supuestos y consideraciones adicionales :thinking:
Se utilizo enumerate en main en la linea 151, https://docs.python.org/3/library/functions.html#enumerate
## Referencias de código externo :book:

## Descuentos
La guía de descuentos se encuentra [link](https://github.com/IIC2233/Syllabus/blob/main/Tareas/Bases%20Generales%20de%20Tareas%20-%20IIC2233.pdf).