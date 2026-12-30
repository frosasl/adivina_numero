"""Entrada y salida del juego: el bucle de la partida.

Ver docs/03-historias.md (HU-04, HU-05) y los mensajes exactos en docs/01-problema.md.
"""

import random
from collections.abc import Callable
from typing import Final

import adivina_numero.juego as juego

PROMPT: Final = "Tu intento: "


def jugar(
    secreto: int,
    leer: Callable[[str], str] = input,
    escribir: Callable[[str], None] = print,
) -> int:
    """HU-04: juega una partida completa y devuelve la cantidad de intentos válidos.

    Pide cada número con leer(PROMPT) y muestra cada mensaje con escribir(...),
    una línea por llamada. No usa input() ni print() directamente.
    """
    escribir("¡Adivina el número! Estoy pensando en un número entre 1 y 100.")

    intentos: int = 0
    numero_jugador: int | None = None
    while numero_jugador != secreto:
        try:
            texto = leer(PROMPT)
            numero_jugador = juego.interpretar_intento(texto)
            intentos += 1
            pista = juego.comparar(numero_jugador, secreto)
            if pista == juego.Pista.CORRECTO:
                mensaje_intentos = (
                    f"{intentos} intento" if intentos == 1 else f"{intentos} intentos"
                )
                escribir(
                    f"¡Correcto! El número era {secreto}. Lo adivinaste en {mensaje_intentos}."
                )
            elif pista == juego.Pista.MAYOR:
                escribir("El número secreto es mayor.")
            else:
                escribir("El número secreto es menor.")
        except juego.EntradaInvalida as error:
            escribir(str(error))

    return intentos


def main() -> None:
    """HU-05: punto de entrada de `adivina` y `python -m adivina_numero`.

    Debe hacer jugar(generar_secreto(random.Random())) y no devolver nada
    (si devolviera los intentos, `adivina` saldría con ese número como código de error).
    """

    jugar(juego.generar_secreto(random.Random()))
