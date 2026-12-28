"""Pasos de tests/features/hu03_pista.feature (HU-03)."""

from pytest_bdd import given, parsers, scenarios, then, when

from adivina_numero.juego import Pista, comparar

scenarios("hu03_pista.feature")


@given(parsers.parse("que el número secreto es {secreto:d}"), target_fixture="secreto")
def secreto_fijo(secreto: int) -> int:
    return secreto


@when(parsers.parse("el jugador intenta {intento:d}"), target_fixture="pista")
def jugador_intenta(secreto: int, intento: int) -> Pista:
    return comparar(intento, secreto)


@then(parsers.parse('la pista es "{esperada}"'))
def pista_es(pista: Pista, esperada: str) -> None:
    assert pista is Pista(esperada)
