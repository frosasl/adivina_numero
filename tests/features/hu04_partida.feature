# language: es
@hu04 @pendiente
Característica: Jugar una partida completa
  Como jugador
  Quiero seguir intentando con pistas hasta acertar y ver cuántos intentos necesité
  Para saber qué tan bien jugué

  # "el juego muestra exactamente" compara TODO lo que se escribió, en orden, sin líneas de más.
  # Las entradas con espacios alrededor se prueban en HU-02 (Gherkin recorta las celdas).

  Escenario: Bienvenida antes de pedir el primer número
    Dado que el número secreto es 42
    Cuando el jugador escribe:
      | entrada |
      | 42      |
    Entonces lo primero que hace el juego es mostrar "¡Adivina el número! Estoy pensando en un número entre 1 y 100."
    Y cada número se pidió con "Tu intento: "

  Escenario: Acertar a la primera
    Dado que el número secreto es 42
    Cuando el jugador escribe:
      | entrada |
      | 42      |
    Entonces el juego muestra exactamente:
      | mensaje                                                        |
      | ¡Adivina el número! Estoy pensando en un número entre 1 y 100. |
      | ¡Correcto! El número era 42. Lo adivinaste en 1 intento.       |
    Y la partida termina con 1 intento

  Escenario: Adivinar siguiendo las pistas
    Dado que el número secreto es 42
    Cuando el jugador escribe:
      | entrada |
      | 50      |
      | 30      |
      | 42      |
    Entonces el juego muestra exactamente:
      | mensaje                                                        |
      | ¡Adivina el número! Estoy pensando en un número entre 1 y 100. |
      | El número secreto es menor.                                    |
      | El número secreto es mayor.                                    |
      | ¡Correcto! El número era 42. Lo adivinaste en 3 intentos.      |
    Y la partida termina con 3 intentos

  Escenario: Las entradas inválidas y fuera de rango no cuentan ni dan pista
    Dado que el número secreto es 42
    Cuando el jugador escribe:
      | entrada |
      | 50      |
      | abc     |
      | 150     |
      | 42      |
    Entonces el juego muestra exactamente:
      | mensaje                                                        |
      | ¡Adivina el número! Estoy pensando en un número entre 1 y 100. |
      | El número secreto es menor.                                    |
      | Entrada inválida: escribe un número entero.                    |
      | Fuera de rango: el número debe estar entre 1 y 100.            |
      | ¡Correcto! El número era 42. Lo adivinaste en 2 intentos.      |
    Y la partida termina con 2 intentos

  Escenario: Un número repetido sí cuenta
    Dado que el número secreto es 42
    Cuando el jugador escribe:
      | entrada |
      | 50      |
      | 50      |
      | 42      |
    Entonces el juego muestra exactamente:
      | mensaje                                                        |
      | ¡Adivina el número! Estoy pensando en un número entre 1 y 100. |
      | El número secreto es menor.                                    |
      | El número secreto es menor.                                    |
      | ¡Correcto! El número era 42. Lo adivinaste en 3 intentos.      |
    Y la partida termina con 3 intentos

  Escenario: Secreto en el extremo inferior
    Dado que el número secreto es 1
    Cuando el jugador escribe:
      | entrada |
      | 100     |
      | 1       |
    Entonces el juego muestra exactamente:
      | mensaje                                                        |
      | ¡Adivina el número! Estoy pensando en un número entre 1 y 100. |
      | El número secreto es menor.                                    |
      | ¡Correcto! El número era 1. Lo adivinaste en 2 intentos.       |
    Y la partida termina con 2 intentos
