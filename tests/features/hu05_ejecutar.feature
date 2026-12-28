# language: es
@hu05 @pendiente
Característica: Ejecutar el juego
  Como jugador
  Quiero arrancar el juego con un solo comando
  Para jugar sin saber cómo está hecho por dentro

  # Escribir del 1 al 100 en orden garantiza acertar, y el número de intentos es igual al secreto.
  # El test lanza un subproceso real con el Python del entorno virtual (no usa "uv run").

  Esquema del escenario: Arrancar y terminar una partida
    Dado que el juego se arranca con <forma>
    Cuando el jugador escribe los números del 1 al 100 en orden
    Entonces la salida empieza con la bienvenida
    Y la salida termina diciendo que acertó en tantos intentos como el número secreto
    Y el programa termina con código 0

    Ejemplos:
      | forma                    |
      | el módulo adivina_numero |
      | el comando adivina       |
