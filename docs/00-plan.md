# 00 · Plan: Fases 1 (Definir) y 2 (Preparar)

Plan aprobado el 2026-12-28, actualizado con lo decidido en la revisión cruzada (`05`).

## Contexto
Práctica de Python: juego de consola "Adivina el número". Sirve también para practicar el flujo
de Ingeniería Agéntica (Definir → Preparar → Construir → Revisar → Aprender).
**El agente hace Definir y Preparar; el desarrollador hace la Construcción (Fase 3)**, guiado por
historias de usuario y tests en rojo que se dejan listos.
Entorno: Windows, Python 3.14, uv 0.13, git.

## Estado
| Paso | Estado |
|------|--------|
| 1. Documentos de Definición | Hecho |
| 2. Revisión cruzada | Hecho |
| 3. Preparar el entorno | Hecho: `check.py` en verde, 53 tests xfailed (5 historias pendientes) |
| 4. Commits | Pendiente, con tu aprobación |

## Reglas y arquitectura
Las reglas del juego (D1–D12), los mensajes exactos y las decisiones de Preparación (P1–P5)
están en `01-problema.md`. El algoritmo y el reparto en funciones están en `02-algoritmo.md`.

Resumen de la arquitectura (lógica pura separada de la entrada/salida):
```
src/adivina_numero/juego.py     # lógica pura, sin print/input
  MINIMO = 1, MAXIMO = 100
  class EntradaInvalida(ValueError)          # str(e) = aviso para el jugador
  class Pista(Enum): MAYOR = "mayor"; MENOR = "menor"; CORRECTO = "correcto"
  def generar_secreto(rng: random.Random) -> int
  def interpretar_intento(texto: str) -> int # lanza EntradaInvalida
  def comparar(intento: int, secreto: int) -> Pista
src/adivina_numero/consola.py   # bucle de partida
  def jugar(secreto: int, leer: Callable[[str], str] = input,
            escribir: Callable[[str], None] = print) -> int   # devuelve intentos
  def main() -> None            # jugar(generar_secreto(random.Random()))
src/adivina_numero/__main__.py  # python -m adivina_numero
```

## Paso 1 — Documentos de Definición (`docs/`)
- `01-problema.md`: objetivo, reglas, mensajes, decisiones de Preparación, fuera de alcance.
- `02-algoritmo.md`: pasos, pseudocódigo y diagrama de flujo (requisito original de la práctica).
- `03-historias.md`: HU-01 a HU-05 con criterios de aceptación verificables.
- `04-casos-de-prueba.md`: índice de casos CP-01 a CP-19 y dónde vive cada uno.
- Casos de prueba híbridos:
  - criterios de aceptación en `tests/features/hu0X_*.feature` (Gherkin en español, pytest-bdd);
  - casos límite de la entrada en `tests/test_juego.py` (`pytest.mark.parametrize`).

## Paso 2 — Revisión cruzada
Un agente independiente revisó `docs/` y los `.feature`; sus hallazgos y la resolución de cada
uno están en `05-revision-cruzada.md`. **Punto de control:** no se pasa a Preparar sin tu
aprobación de los documentos.

## Paso 3 — Preparar el entorno
- `git init` (rama `main`), `.gitignore` (Python/uv), `.python-version` (3.14).
- `pyproject.toml`: `[build-system]`, estructura `src/`, `requires-python >=3.14`, script
  `adivina`. Dependencias de desarrollo: pytest, pytest-bdd ≥8, pytest-timeout, ruff, mypy.
  Configuración:
  - ruff: reglas `E,F,I,B,UP,SIM` y formato;
  - mypy en modo `strict`;
  - pytest: marcadores registrados (`hu01`…`hu05`, `pendiente`), `bdd_features_base_dir` y `timeout`.
- Esqueletos de `src/adivina_numero/` con firmas, docstrings y `raise NotImplementedError`.
- Tests:
  - `tests/step_defs/test_hu0X_*.py` con `scenarios(...)` y los pasos;
  - `tests/test_juego.py` parametrizado;
  - `tests/conftest.py` convierte la marca `pendiente` en
    `xfail(strict=True, raises=NotImplementedError)`.
  - **Flujo por historia:** quitar `@pendiente` → ver rojo → implementar → ver verde.
- `scripts/check.py`: un solo comando (`uv run python scripts/check.py`) que corre
  `ruff format --check`, `ruff check`, `mypy` y `pytest`, con salida clara y código de error.
- `.githooks/pre-commit` llama a `scripts/check.py`; `git config core.hooksPath .githooks`.
- `AGENTS.md` (≤100 líneas):
  - mapa del repo, comandos y convenciones (nombres en español, tipos, `juego.py` sin I/O);
  - flujo por historia y trampas conocidas;
  - sección vacía "Aprendizajes" para la Fase 4.

  `CLAUDE.md` contiene solo `@AGENTS.md`.
- `README.md` corto: qué es y cómo jugar.

## Paso 4 — Commits (con tu aprobación)
Dos commits en `main`: "docs: definición" y "chore: preparar entorno".

## Verificación de la Preparación
- `uv sync` instala sin errores.
- `uv run python scripts/check.py` termina en verde: formato, lint y mypy OK, y pytest con
  todos los tests como `xfailed` (0 fallos).
- Quitar temporalmente la marca `pendiente` deja los tests en rojo por `NotImplementedError`:
  así se prueba que los tests realmente verifican algo.
- `sh .githooks/pre-commit` devuelve 0, y distinto de 0 si se rompe un test a propósito.
- `AGENTS.md` tiene 100 líneas o menos; cada caso de `04` tiene su escenario o test.
- `uv run pytest -v` lista los escenarios Gherkin con sus nombres en español.
