# AGENTS.md — Adivina el número

Juego de consola en Python: adivinar un número secreto entre 1 y 100 con pistas mayor/menor.
Práctica de Ingeniería Agéntica: **la Construcción la hace el desarrollador**. Un agente puede
explicar, revisar y proponer, pero no implementa historias completas si no se le pide.

## Mapa
| Ruta | Qué hay |
|------|---------|
| `MEMORY.md` | **Leer al empezar.** Estado actual, decisiones y aprendizajes entre sesiones (≤50 líneas; actualizarlo al cerrar cada historia) |
| `docs/00-plan.md` | Plan de Definición y Preparación, y su estado |
| `docs/01-problema.md` | Reglas D1–D12, **mensajes exactos**, decisiones de entorno P1–P5 |
| `docs/02-algoritmo.md` | Pasos, pseudocódigo, diagrama y qué función hace cada paso |
| `docs/03-historias.md` | HU-01..HU-05 con criterios de aceptación (fuente de verdad) |
| `docs/04-casos-de-prueba.md` | Índice de casos CP-01..CP-19 y cómo funciona la marca `pendiente` |
| `docs/05-revision-cruzada.md` | Hallazgos de la revisión cruzada y su resolución |
| `src/adivina_numero/juego.py` | Lógica pura: `generar_secreto`, `interpretar_intento`, `comparar` |
| `src/adivina_numero/consola.py` | Entrada/salida: `jugar`, `main` |
| `tests/features/*.feature` | Aceptación en Gherkin (español) |
| `tests/step_defs/test_hu0X_*.py` | Pasos de cada `.feature` |
| `tests/test_juego.py` | Casos límite de HU-02 |
| `tests/conftest.py` | Convierte `pendiente` en xfail estricto |
| `scripts/check.py` | Verificación completa |

## Comandos (PowerShell o bash, desde la raíz)
```
uv sync                                  # instalar / actualizar el entorno
git config core.hooksPath .githooks      # una vez por clon: activa el hook pre-commit
uv run python scripts/check.py           # TODO: formato + lint + tipos + tests
uv run pytest -m hu02 -v                 # tests de una historia
uv run pytest --runxfail -m hu03         # ver en rojo una historia aún marcada
uv run ruff format                       # formatear
uv run adivina                           # jugar
```
"Terminado" = `scripts/check.py` en verde. No basta con que lo diga el agente o el desarrollador.

## Flujo por historia (orden HU-01 → HU-05)
1. Leer la historia en `docs/03-historias.md` y su `.feature`.
2. Quitar la marca: `@pendiente` en `tests/features/hu0X_*.feature`
   (HU-02 también `pytest.mark.pendiente` en `tests/test_juego.py`).
3. `uv run pytest -m hu0X` → ver **rojo**.
4. Implementar en `src/` hasta ver **verde**; luego `scripts/check.py`.
5. Leer el diff y hacer un commit pequeño por historia (el hook corre `check.py`).

La marca `pendiente` solo tolera `NotImplementedError`. Cualquier otro error sale en rojo.
Un test que ya pasa con la marca puesta también sale en rojo, como XPASS estricto.

## Convenciones
- Nombres de funciones, variables y mensajes en **español**; código con tipos (mypy `strict`).
- `juego.py` no usa `input()` ni `print()`. Toda la entrada/salida va en `consola.py`, mediante
  los parámetros `leer`/`escribir`.
- Los mensajes al jugador son **exactamente** los de `docs/01-problema.md`. Si cambias uno,
  cambia también los docs y los `.feature`.
- Los avisos de entrada viajan como `str(EntradaInvalida)`.
- `main()` devuelve `None`.
- No cambies un test para que pase. Si la especificación está mal, corrige primero
  `docs/03-historias.md` y el `.feature`, y deja anotado el porqué.
- Ruff: líneas de 100 como máximo; reglas `E,F,I,B,UP,SIM`. Ejecuta `uv run ruff format`
  antes de commitear.
- Git solo local, rama `main`. Nunca `--no-verify`.

## Trampas conocidas
- `int("4_2") == 42`, `int("+5") == 5`, `int("４２") == 42`: `int()` solo no valida el formato.
- `"²".isdigit()` es `True` pero `int("²")` falla; `int()` falla con más de 4300 dígitos.
  Pista: valida el formato **antes** de convertir (dígitos ASCII `0-9`), y decide si está fuera
  de rango sin depender de convertir números enormes.
- En los pasos de Gherkin, el texto después de `Dado` empieza con "que …".
- Las celdas de las tablas Gherkin se recortan: no sirven para probar espacios.
- En Windows, la salida redirigida usa cp1252. Los tests de HU-05 ya fuerzan UTF-8.
- En `jugar`, un `except` demasiado amplio puede tragarse errores. Captura solo
  `EntradaInvalida`.

## Aprendizajes
<!-- Fase 4: cada corrección importante se vuelve una regla aquí (fecha · regla · porqué). -->
- 2026-12-29 · Mensajes de commit con tipo según el cambio: `feat(hu0X): …` para una historia,
  `fix: …` para errores, `docs: …`, `test: …` y `chore: …` (solo tareas sin cambio de
  comportamiento). Por qué: el commit de HU-01 usó `chore:` y el historial debe mostrar qué
  commits agregan funcionalidad.
