"""Configuración común de los tests.

La marca `pendiente` (etiqueta @pendiente en los .feature, pytest.mark.pendiente en los
módulos) indica una historia sin construir. Se convierte en un xfail estricto que solo
tolera NotImplementedError: cualquier otro fallo, o un test que ya pasa con la marca
puesta, sale en rojo. Ver docs/04-casos-de-prueba.md.
"""

import pytest

XFAIL_PENDIENTE = pytest.mark.xfail(
    strict=True,
    raises=NotImplementedError,
    reason="historia pendiente: quita la marca 'pendiente' al empezarla",
)


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    for item in items:
        if item.get_closest_marker("pendiente") is not None:
            item.add_marker(XFAIL_PENDIENTE)
