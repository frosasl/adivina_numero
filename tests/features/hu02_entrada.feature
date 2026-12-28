# language: es
@hu02 @pendiente
Característica: Interpretar lo que escribe el jugador
  Como jugador
  Quiero que el juego entienda el número que escribo y me avise si escribí algo incorrecto
  Para no perder intentos por errores de tecleo

  # Estos escenarios son la aceptación. Los casos límite (vacío, 4.5, 4_2, +5, -5, ４２, ²,
  # números enormes...) están en tests/test_juego.py. La repetición de 42 y abc es intencional.

  Escenario: Un número válido se acepta
    Cuando el jugador escribe "42"
    Entonces el intento es 42

  Escenario: Los espacios alrededor se ignoran
    Cuando el jugador escribe "  7  "
    Entonces el intento es 7

  Escenario: Un texto que no es número se rechaza
    Cuando el jugador escribe "abc"
    Entonces se rechaza con el mensaje "Entrada inválida: escribe un número entero."

  Escenario: Un número fuera de rango se rechaza
    Cuando el jugador escribe "150"
    Entonces se rechaza con el mensaje "Fuera de rango: el número debe estar entre 1 y 100."
