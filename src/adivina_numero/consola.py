"""Entrada y salida del juego: el bucle de la partida.

Ver docs/03-historias.md (HU-04, HU-05) y los mensajes exactos en docs/01-problema.md.
"""

from collections.abc import Callable
from typing import Final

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
    raise NotImplementedError("HU-04 pendiente")


def main() -> None:
    """HU-05: punto de entrada de `adivina` y `python -m adivina_numero`.

    Debe hacer jugar(generar_secreto(random.Random())) y no devolver nada
    (si devolviera los intentos, `adivina` saldría con ese número como código de error).
    """
    raise NotImplementedError("HU-05 pendiente")
