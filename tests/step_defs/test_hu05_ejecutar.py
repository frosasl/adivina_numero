"""Pasos de tests/features/hu05_ejecutar.feature (HU-05).

Lanza el juego como un proceso real. En Windows la salida redirigida usa cp1252, por eso el
hijo recibe PYTHONIOENCODING=utf-8 y el padre decodifica en UTF-8.
"""

import os
import shutil
import subprocess
import sys
import sysconfig

from pytest_bdd import given, parsers, scenarios, then, when

scenarios("hu05_ejecutar.feature")

BIENVENIDA = "¡Adivina el número! Estoy pensando en un número entre 1 y 100."


@given(parsers.parse("que el juego se arranca con {forma}"), target_fixture="comando")
def comando_de_arranque(forma: str) -> list[str]:
    if forma == "el módulo adivina_numero":
        return [sys.executable, "-m", "adivina_numero"]
    if forma == "el comando adivina":
        ejecutable = shutil.which("adivina", path=sysconfig.get_path("scripts"))
        assert ejecutable is not None, "No existe el comando 'adivina': ejecuta `uv sync`"
        return [ejecutable]
    raise ValueError(f"Forma de arranque desconocida: {forma}")


@when("el jugador escribe los números del 1 al 100 en orden", target_fixture="ejecucion")
def escribe_del_1_al_100(comando: list[str]) -> subprocess.CompletedProcess[str]:
    entrada = "".join(f"{numero}\n" for numero in range(1, 101))
    ejecucion = subprocess.run(
        comando,
        input=entrada,
        capture_output=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        timeout=8,
        check=False,
    )
    if ejecucion.returncode != 0 and "NotImplementedError" in ejecucion.stderr:
        ultima_linea = ejecucion.stderr.strip().splitlines()[-1]
        raise NotImplementedError(f"El juego aún no está construido: {ultima_linea}")
    return ejecucion


@then("la salida empieza con la bienvenida")
def empieza_con_bienvenida(ejecucion: subprocess.CompletedProcess[str]) -> None:
    assert ejecucion.stdout.startswith(BIENVENIDA), ejecucion.stdout[:200]


@then("la salida termina diciendo que acertó en tantos intentos como el número secreto")
def termina_acertando(ejecucion: subprocess.CompletedProcess[str]) -> None:
    salida = ejecucion.stdout.rstrip()
    for secreto in range(1, 101):
        palabra = "intento" if secreto == 1 else "intentos"
        final = f"¡Correcto! El número era {secreto}. Lo adivinaste en {secreto} {palabra}."
        if salida.endswith(final):
            return
    raise AssertionError(f"Final inesperado: {salida[-200:]!r}")


@then(parsers.parse("el programa termina con código {codigo:d}"))
def termina_con_codigo(ejecucion: subprocess.CompletedProcess[str], codigo: int) -> None:
    assert ejecucion.returncode == codigo, ejecucion.stderr
