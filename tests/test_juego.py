"""Casos límite de HU-02: interpretar_intento (CP-08, CP-09 y CP-10).

Los mensajes se escriben literales a propósito: son la especificación (docs/01-problema.md).
"""

import pytest

from adivina_numero.juego import EntradaInvalida, interpretar_intento

pytestmark = [pytest.mark.hu02, pytest.mark.pendiente]

INVALIDA = "Entrada inválida: escribe un número entero."
FUERA_DE_RANGO = "Fuera de rango: el número debe estar entre 1 y 100."


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [
        pytest.param("1", 1, id="minimo"),
        pytest.param("100", 100, id="maximo"),
        pytest.param("42", 42, id="normal"),
        pytest.param(" 42 ", 42, id="espacios"),
        pytest.param("\t8\n", 8, id="tab-y-salto"),
        pytest.param("007", 7, id="ceros-izquierda"),
        pytest.param("0100", 100, id="ceros-izquierda-maximo"),
    ],
)
def test_acepta_enteros_validos(texto: str, esperado: int) -> None:
    resultado = interpretar_intento(texto)
    assert type(resultado) is int
    assert resultado == esperado


@pytest.mark.parametrize(
    "texto",
    [
        pytest.param("", id="vacio"),
        pytest.param("   ", id="solo-espacios"),
        pytest.param("abc", id="texto"),
        pytest.param("4.5", id="decimal-punto"),
        pytest.param("4,5", id="decimal-coma"),
        pytest.param("4_2", id="guion-bajo"),
        pytest.param("+5", id="signo-mas"),
        pytest.param("4 2", id="espacio-en-medio"),
        pytest.param("4\n2", id="salto-en-medio"),
        pytest.param("--5", id="doble-menos"),
        pytest.param("5-", id="menos-al-final"),
        pytest.param("-", id="solo-menos"),
        pytest.param("- 5", id="menos-separado"),
        pytest.param("４２", id="digitos-ancho-completo"),
        pytest.param("٤٢", id="digitos-arabigos"),
        pytest.param("²", id="superindice"),
    ],
)
def test_rechaza_lo_que_no_es_entero(texto: str) -> None:
    with pytest.raises(EntradaInvalida) as error:
        interpretar_intento(texto)
    assert str(error.value) == INVALIDA


@pytest.mark.parametrize(
    "texto",
    [
        pytest.param("0", id="cero"),
        pytest.param("-0", id="menos-cero"),
        pytest.param("000", id="ceros"),
        pytest.param("-5", id="negativo"),
        pytest.param("101", id="uno-mas-del-maximo"),
        pytest.param("1000", id="mil"),
        pytest.param("9" * 5000, id="5000-digitos"),
        pytest.param("-" + "9" * 5000, id="menos-5000-digitos"),
    ],
)
def test_rechaza_fuera_de_rango(texto: str) -> None:
    with pytest.raises(EntradaInvalida) as error:
        interpretar_intento(texto)
    assert str(error.value) == FUERA_DE_RANGO
