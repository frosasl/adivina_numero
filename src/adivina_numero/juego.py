"""Lógica pura del juego: sin input() ni print().

Ver docs/03-historias.md (HU-01, HU-02, HU-03) y docs/01-problema.md (reglas D1-D6).
"""

import random
from enum import Enum
from typing import Final

MINIMO: Final = 1
MAXIMO: Final = 100

MENSAJE_INVALIDA: Final = "Entrada inválida: escribe un número entero."
MENSAJE_FUERA_DE_RANGO: Final = f"Fuera de rango: el número debe estar entre {MINIMO} y {MAXIMO}."


class EntradaInvalida(ValueError):
    """El texto del jugador no es un intento válido.

    str(error) es el aviso exacto que verá el jugador: MENSAJE_INVALIDA o MENSAJE_FUERA_DE_RANGO.
    """


class Pista(Enum):
    """Resultado de comparar un intento con el número secreto."""

    MAYOR = "mayor"  # el número secreto es MAYOR que el intento
    MENOR = "menor"  # el número secreto es MENOR que el intento
    CORRECTO = "correcto"


def generar_secreto(rng: random.Random) -> int:
    """HU-01: devuelve un número entre MINIMO y MAXIMO (ambos incluidos).

    Usa solo el generador `rng` recibido, nunca el módulo `random` global.
    """
    raise NotImplementedError("HU-01 pendiente")


def interpretar_intento(texto: str) -> int:
    """HU-02: convierte lo que escribió el jugador en un intento válido.

    Acepta un "-" opcional seguido de dígitos ASCII 0-9, ignorando los espacios en blanco
    alrededor. Lanza EntradaInvalida(MENSAJE_INVALIDA) si no tiene ese formato y
    EntradaInvalida(MENSAJE_FUERA_DE_RANGO) si queda fuera de MINIMO..MAXIMO.
    No debe lanzar ninguna otra excepción.
    """
    raise NotImplementedError("HU-02 pendiente")


def comparar(intento: int, secreto: int) -> Pista:
    """HU-03: indica si el secreto es mayor, menor o igual al intento."""
    raise NotImplementedError("HU-03 pendiente")
