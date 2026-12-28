"""Verificación completa del proyecto: formato, lint, tipos y tests.

Uso: uv run python scripts/check.py

Corre todos los pasos aunque alguno falle, para ver todos los errores de una vez.
Termina con código 0 solo si todo pasa. El hook .githooks/pre-commit lo ejecuta en cada commit.
"""

import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

PASOS: list[tuple[str, list[str]]] = [
    ("Formato (ruff format --check)", ["ruff", "format", "--check"]),
    ("Lint (ruff check)", ["ruff", "check"]),
    ("Tipos (mypy --strict)", ["mypy"]),
    ("Tests (pytest)", ["pytest", "-q"]),
]


def historias_pendientes() -> list[str]:
    """Historias que aún llevan la marca `pendiente` (en sus .feature o en test_juego.py)."""
    pendientes: set[str] = set()
    for feature in sorted((RAIZ / "tests" / "features").glob("*.feature")):
        etiquetas = re.findall(r"@(\w+)", feature.read_text(encoding="utf-8"))
        if "pendiente" in etiquetas:
            pendientes.update(e.upper() for e in etiquetas if re.fullmatch(r"hu\d+", e))
    test_juego = (RAIZ / "tests" / "test_juego.py").read_text(encoding="utf-8")
    if "pytest.mark.pendiente" in test_juego:
        pendientes.add("HU02")
    return sorted(pendientes)


def main() -> int:
    fallidos: list[str] = []
    for nombre, comando in PASOS:
        print(f"\n=== {nombre} ===", flush=True)
        resultado = subprocess.run([sys.executable, "-m", *comando], cwd=RAIZ, check=False)
        if resultado.returncode != 0:
            fallidos.append(nombre)

    print("\n=== Resumen ===")
    pendientes = historias_pendientes()
    print("Historias pendientes: " + (", ".join(pendientes) if pendientes else "ninguna"))
    if fallidos:
        print("FALLA: " + "; ".join(fallidos))
        return 1
    print("OK: todo en verde")
    return 0


if __name__ == "__main__":
    sys.exit(main())
