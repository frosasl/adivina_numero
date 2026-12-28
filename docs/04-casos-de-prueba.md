# 04 · Casos de prueba

Los casos son **ejecutables**: este documento es solo el índice. El detalle vive en:
- `tests/features/*.feature`: criterios de aceptación en Gherkin (español), con pytest-bdd.
  Sus pasos están en `tests/step_defs/`.
- `tests/test_juego.py`: casos límite de la entrada, con `pytest.mark.parametrize`.

Hay repeticiones intencionales entre ambos (por ejemplo `42` y `abc`): los escenarios dicen
*qué* se acepta y los tests de `test_juego.py` cubren *todos* los bordes.

## Historias pendientes: la marca `pendiente`
- En los `.feature` es la etiqueta `@pendiente`; en `test_juego.py`, el marcador
  `pytest.mark.pendiente` del módulo.
- `tests/conftest.py` convierte esa marca en `xfail(strict=True, raises=NotImplementedError)`:
  - Mientras el código sea un esqueleto (`raise NotImplementedError`), el test sale como
    **xfailed** y la verificación queda en verde.
  - Si falla por **otra** razón (un paso sin definir, una firma equivocada, una aserción),
    sale como **fallo**: no se esconde.
  - Si ya pasa pero la marca sigue, sale como **fallo** (XPASS estricto): obliga a quitarla.
- **Flujo por historia:** quitar la marca → ver rojo → implementar → ver verde.

## HU-01 · Generar el número secreto
| ID | Caso | Esperado | Dónde |
|----|------|----------|-------|
| CP-01 | Semillas 0–1999 | Todos los secretos en 1–100 | `hu01_secreto.feature` · El secreto siempre está dentro del rango |
| CP-02 | Semillas 0–1999 | Aparecen el 1 y el 100 | `hu01_secreto.feature` · Los dos extremos del rango pueden salir |
| CP-03 | Dos generadores con semilla 7 | Misma secuencia de 20 secretos | `hu01_secreto.feature` · El secreto depende solo del generador recibido |

## HU-02 · Interpretar la entrada
| ID | Entrada | Esperado | Dónde |
|----|---------|----------|-------|
| CP-04 | `42` | 42 | `hu02_entrada.feature` · Un número válido se acepta |
| CP-05 | `  7  ` | 7 | `hu02_entrada.feature` · Los espacios alrededor se ignoran |
| CP-06 | `abc` | Entrada inválida | `hu02_entrada.feature` · Un texto que no es número se rechaza |
| CP-07 | `150` | Fuera de rango | `hu02_entrada.feature` · Un número fuera de rango se rechaza |
| CP-08 | `1`, `100`, `42`, ` 42 `, `\t8\n`, `007`, `0100` | 1, 100, 42, 42, 8, 7, 100 | `test_juego.py::test_acepta_enteros_validos` |
| CP-09 | ``, `   `, `abc`, `4.5`, `4,5`, `4_2`, `+5`, `4 2`, `4\n2`, `--5`, `5-`, `-`, `- 5`, `４２`, `٤٢`, `²` | Entrada inválida | `test_juego.py::test_rechaza_lo_que_no_es_entero` |
| CP-10 | `0`, `-0`, `000`, `-5`, `101`, `1000`, `9`×5000 dígitos, `-` + `9`×5000 dígitos | Fuera de rango | `test_juego.py::test_rechaza_fuera_de_rango` |

En CP-09 y CP-10 se comprueba el mensaje con `str(error)`, y que la excepción sea
`EntradaInvalida` (cualquier otra excepción es un fallo, CA-02.4).

## HU-03 · Comparar y dar pista
| ID | Caso | Esperado | Dónde |
|----|------|----------|-------|
| CP-11 | 7 combinaciones secreto/intento, incluidos los extremos 1 y 100 | mayor / menor / correcto | `hu03_pista.feature` · Pista según el intento |

## HU-04 · Partida completa
| ID | Secreto · entradas | Esperado | Dónde |
|----|--------------------|----------|-------|
| CP-12 | 42 · `42` | Bienvenida antes de la primera lectura; cada lectura con `Tu intento: ` | Bienvenida antes de pedir el primer número |
| CP-13 | 42 · `42` | Salida exacta, "…en 1 intento." y devuelve 1 | Acertar a la primera |
| CP-14 | 42 · `50`, `30`, `42` | menor, mayor, "…en 3 intentos." y devuelve 3 | Adivinar siguiendo las pistas |
| CP-15 | 42 · `50`, `abc`, `150`, `42` | menor, inválida, fuera de rango (sin pistas extra), "…en 2 intentos." | Las entradas inválidas y fuera de rango no cuentan ni dan pista |
| CP-16 | 42 · `50`, `50`, `42` | menor, menor, "…en 3 intentos." | Un número repetido sí cuenta |
| CP-17 | 1 · `100`, `1` | menor, "…El número era 1… en 2 intentos." | Secreto en el extremo inferior |

Todos en `hu04_partida.feature`.

## HU-05 · Ejecutar el juego
| ID | Forma de arrancar | Esperado | Dónde |
|----|-------------------|----------|-------|
| CP-18 | `python -m adivina_numero` con entrada 1..100 | Bienvenida; "El número era N… en N intento(s)."; código 0 | `hu05_ejecutar.feature` · Arrancar y terminar una partida |
| CP-19 | comando `adivina` con entrada 1..100 | Igual que CP-18 | `hu05_ejecutar.feature` · Arrancar y terminar una partida |

## Notas para los tests (Preparación)
- **HU-04:** la entrada se simula con un `leer` falso que registra el texto con el que lo llaman
  y entrega las entradas en orden. Si se le piden más de las que hay, lanza una excepción que
  hereda de `BaseException`. Así un `except Exception` en `jugar` no puede tragársela y dejar el
  bucle colgado. Además se usa `pytest-timeout` como red de seguridad.
- **HU-05:** el juego corre en un subproceso con `sys.executable -m adivina_numero` y con el
  ejecutable `adivina` de `sysconfig.get_path("scripts")`. El hijo recibe
  `os.environ` + `PYTHONIOENCODING=utf-8`, el padre decodifica con `encoding="utf-8"` y hay
  `timeout`. Si el hijo falla con `NotImplementedError`, el paso relanza `NotImplementedError`
  para que la marca `pendiente` funcione igual que en las demás historias.
- **HU-01:** los tests nunca fijan el valor esperado de una semilla concreta, porque eso los
  ataría a `randint`, `randrange` o `choice`.
