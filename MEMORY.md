# MEMORY.md — Adivina el número
Memoria del proyecto entre sesiones. Máximo ~50 líneas: resume o elimina lo que ya no aporte.

## Estado actual
- Fase 1 (Definir) y Fase 2 (Preparar) terminadas: commits `1b1a46c` y `e46feef`.
- Fase 3 (Construir) la hace el desarrollador, una historia a la vez (HU-01 → HU-05).
- HU-01 (`generar_secreto`) TERMINADA: `rng.randint(MINIMO, MAXIMO)`, commit `c99b292`.
- HU-02 (`interpretar_intento`) EN CURSO: `@pendiente` quitado del `.feature` (4 escenarios
  en rojo, esperado). Falta quitar `pytest.mark.pendiente` en `tests/test_juego.py`.
- HU-03, HU-04 y HU-05 pendientes (esqueletos con `NotImplementedError`).
- `scripts/check.py` muestra qué historias siguen pendientes.

## Decisiones (y por qué)
- Rango 1–100, intentos ilimitados, sin salir ni "jugar otra vez": fiel al enunciado de la práctica.
- Entrada inválida y fuera de rango avisan con mensajes distintos y NO cuentan como intento.
- `+5` se rechaza a propósito (formato = `-` opcional + dígitos ASCII); `-5` es "fuera de rango".
- Solo dígitos ASCII `0-9`: `４２`, `٤٢`, `²` son inválidos; un número enorme es fuera de rango.
- Números repetidos cuentan. Mensajes exactos en `docs/01-problema.md` (fuente única).
- Lógica pura en `juego.py`; entrada/salida solo en `consola.py` mediante `leer`/`escribir`
  inyectados, para poder probarla sin consola.
- Avisos de entrada viajan como `str(EntradaInvalida)`; `main() -> None` (si devolviera los
  intentos, el comando `adivina` saldría con ese número como código de error).
- Tests híbridos: aceptación en Gherkin español (pytest-bdd) y casos límite en pytest.
- Marca `pendiente` = xfail estricto que solo tolera `NotImplementedError`: un paso roto o una
  historia terminada con la marca puesta salen en rojo.
- Git solo local; sustituto del CI = `check.py` a mano + hook `pre-commit` en `.githooks/`.
- Sin modo debug: la verificación se hace con tests.

## Deuda conocida
- Ctrl+C o fin de entrada (EOF) muestran el traceback de Python (fuera de alcance).
- `core.hooksPath` no viaja con el repo: en un clon nuevo hay que activarlo a mano.
- No se ha probado commitear desde el IDE (¿`uv` en el PATH del hook?).

## Aprendizajes y errores a evitar
- `int()` no valida formato: `int("4_2")`, `int("+5")`, `int("４２")` funcionan; `int("²")`
  falla aunque `"²".isdigit()` sea `True`; más de 4300 dígitos falla.
- En Windows la salida redirigida usa cp1252: subprocesos con `PYTHONIOENCODING=utf-8` y
  decodificar en UTF-8.
- Gherkin: tras `Dado` el texto empieza con "que …"; las celdas de tabla se recortan.
- `git config core.autocrlf` convierte a CRLF: `.gitattributes` fuerza LF (el hook lo necesita).
- Commits con tipo según el cambio (`feat(hu0X):`, `fix:`, `docs:`…); ver `AGENTS.md`.
- Los tests se validaron contra una implementación de referencia desechable (53/53 en verde).

## Próximos pasos
- Terminar HU-02, luego HU-03, HU-04 y HU-05; un commit `feat(hu0X)` por historia.
- Fase 4 tras cada historia: leer el diff, revisión del agente, regla nueva en `AGENTS.md`.
