# language: es
@hu03 @pendiente
Característica: Comparar el intento y dar una pista
  Como jugador
  Quiero saber si el número secreto es mayor o menor que mi intento
  Para acercarme a la respuesta

  Esquema del escenario: Pista según el intento
    Dado que el número secreto es <secreto>
    Cuando el jugador intenta <intento>
    Entonces la pista es "<pista>"

    Ejemplos:
      | secreto | intento | pista    |
      | 42      | 30      | mayor    |
      | 42      | 50      | menor    |
      | 42      | 42      | correcto |
      | 100     | 1       | mayor    |
      | 1       | 100     | menor    |
      | 1       | 1       | correcto |
      | 100     | 100     | correcto |
