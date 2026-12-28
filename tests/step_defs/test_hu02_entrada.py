"""Pasos de tests/features/hu02_entrada.feature (HU-02)."""

from pytest_bdd import parsers, scenarios, then, when

from adivina_numero.juego import EntradaInvalida, interpretar_intento

scenarios("hu02_entrada.feature")


@when(parsers.parse('el jugador escribe "{texto}"'), target_fixture="resultado")
def jugador_escribe(texto: str) -> int | EntradaInvalida:
    try:
        return interpretar_intento(texto)
    except EntradaInvalida as error:
        return error


@then(parsers.parse("el intento es {esperado:d}"))
def intento_es(resultado: int | EntradaInvalida, esperado: int) -> None:
    assert not isinstance(resultado, EntradaInvalida), f"Se rechazó: {resultado}"
    assert type(resultado) is int
    assert resultado == esperado


@then(parsers.parse('se rechaza con el mensaje "{mensaje}"'))
def se_rechaza(resultado: int | EntradaInvalida, mensaje: str) -> None:
    assert isinstance(resultado, EntradaInvalida), f"Se aceptó como {resultado!r}"
    assert str(resultado) == mensaje
