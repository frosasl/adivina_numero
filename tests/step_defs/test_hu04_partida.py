"""Pasos de tests/features/hu04_partida.feature (HU-04)."""

from dataclasses import dataclass

from pytest_bdd import given, parsers, scenarios, then, when

from adivina_numero.consola import jugar

scenarios("hu04_partida.feature")


class EntradasAgotadas(BaseException):
    """El juego pidió más entradas de las que preparó el escenario.

    Hereda de BaseException para que un `except Exception` en jugar() no pueda tragársela
    y dejar el bucle colgado.
    """


@dataclass
class Partida:
    entradas: list[str]
    eventos: list[tuple[str, str]]  # ("leer", prompt) o ("escribir", mensaje), en orden
    intentos: int

    def mostrados(self) -> list[str]:
        return [texto for tipo, texto in self.eventos if tipo == "escribir"]

    def prompts(self) -> list[str]:
        return [texto for tipo, texto in self.eventos if tipo == "leer"]


def _columna(datatable: list[list[str]]) -> list[str]:
    """Primera columna de una tabla Gherkin, sin la fila de encabezado."""
    return [fila[0] for fila in datatable[1:]]


@given(parsers.parse("que el número secreto es {secreto:d}"), target_fixture="secreto")
def secreto_fijo(secreto: int) -> int:
    return secreto


@when("el jugador escribe:", target_fixture="partida")
def jugador_escribe(secreto: int, datatable: list[list[str]]) -> Partida:
    entradas = _columna(datatable)
    por_leer = iter(entradas)
    eventos: list[tuple[str, str]] = []

    def leer(prompt: str) -> str:
        eventos.append(("leer", prompt))
        try:
            return next(por_leer)
        except StopIteration:
            raise EntradasAgotadas(f"Se pidió una entrada más de las {len(entradas)}") from None

    def escribir(mensaje: str) -> None:
        eventos.append(("escribir", mensaje))

    intentos = jugar(secreto, leer, escribir)
    return Partida(entradas, eventos, intentos)


@then(parsers.parse('lo primero que hace el juego es mostrar "{mensaje}"'))
def primero_muestra(partida: Partida, mensaje: str) -> None:
    assert partida.eventos, "El juego no hizo nada"
    assert partida.eventos[0] == ("escribir", mensaje)


@then(parsers.parse('cada número se pidió con "{prompt}"'))
def cada_numero_pedido_con(partida: Partida, prompt: str) -> None:
    assert partida.prompts() == [prompt] * len(partida.entradas)


@then("el juego muestra exactamente:")
def muestra_exactamente(partida: Partida, datatable: list[list[str]]) -> None:
    assert partida.mostrados() == _columna(datatable)


@then(
    parsers.re(r"la partida termina con (?P<intentos>\d+) intentos?"),
    converters={"intentos": int},
)
def termina_con(partida: Partida, intentos: int) -> None:
    assert partida.intentos == intentos
