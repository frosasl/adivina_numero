"""Pasos de tests/features/hu01_secreto.feature (HU-01)."""

import random

from pytest_bdd import given, parsers, scenarios, then

from adivina_numero.juego import generar_secreto

scenarios("hu01_secreto.feature")


@given(
    parsers.parse("que se generan secretos con las semillas de {desde:d} a {hasta:d}"),
    target_fixture="secretos",
)
def secretos_por_semilla(desde: int, hasta: int) -> list[int]:
    return [generar_secreto(random.Random(semilla)) for semilla in range(desde, hasta + 1)]


@then(parsers.parse("todos los secretos están entre {minimo:d} y {maximo:d}"))
def todos_en_rango(secretos: list[int], minimo: int, maximo: int) -> None:
    no_enteros = [s for s in secretos if type(s) is not int]
    assert not no_enteros, f"Secretos que no son int: {no_enteros[:10]}"
    fuera = [s for s in secretos if not minimo <= s <= maximo]
    assert not fuera, f"Secretos fuera de {minimo}..{maximo}: {fuera[:10]}"


@then(parsers.parse("entre los secretos aparecen el {primero:d} y el {segundo:d}"))
def aparecen_extremos(secretos: list[int], primero: int, segundo: int) -> None:
    assert primero in secretos, f"Nunca salió el {primero}"
    assert segundo in secretos, f"Nunca salió el {segundo}"


@given(
    parsers.parse("que se crean dos generadores con la semilla {semilla:d}"),
    target_fixture="generadores",
)
def dos_generadores(semilla: int) -> tuple[random.Random, random.Random]:
    return random.Random(semilla), random.Random(semilla)


@then(parsers.parse("ambos producen la misma secuencia de {cantidad:d} secretos"))
def misma_secuencia(generadores: tuple[random.Random, random.Random], cantidad: int) -> None:
    uno, otro = generadores
    primera = [generar_secreto(uno) for _ in range(cantidad)]
    segunda = [generar_secreto(otro) for _ in range(cantidad)]
    assert primera == segunda, "generar_secreto no usa (solo) el generador que recibe"
