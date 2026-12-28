# language: es
@hu01 @pendiente
Característica: Generar el número secreto
  Como jugador
  Quiero que el juego elija un número secreto al azar entre 1 y 100
  Para que cada partida sea un reto distinto

  Escenario: El secreto siempre está dentro del rango
    Dado que se generan secretos con las semillas de 0 a 1999
    Entonces todos los secretos están entre 1 y 100

  Escenario: Los dos extremos del rango pueden salir
    Dado que se generan secretos con las semillas de 0 a 1999
    Entonces entre los secretos aparecen el 1 y el 100

  Escenario: El secreto depende solo del generador recibido
    Dado que se crean dos generadores con la semilla 7
    Entonces ambos producen la misma secuencia de 20 secretos
