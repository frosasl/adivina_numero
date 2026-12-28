# 03 · Historias de usuario

Orden sugerido de construcción: HU-01 → HU-02 → HU-03 → HU-04 → HU-05.

Una historia está **terminada** cuando:
1. se le quitó la marca de pendiente (`@pendiente` en su `.feature`; en HU-02 también en
   `tests/test_juego.py`),
2. todos sus escenarios y tests pasan, y
3. `uv run python scripts/check.py` está en verde.

La palabra del agente o del desarrollador no basta.

---

## HU-01 · Generar el número secreto
**Como** jugador **quiero** que el juego elija un número secreto al azar entre 1 y 100
**para** que cada partida sea un reto distinto.

Función: `generar_secreto(rng: random.Random) -> int` en `juego.py`.

Criterios de aceptación:
- CA-01.1 El número siempre está entre 1 y 100, ambos incluidos.
- CA-01.2 Tanto el 1 como el 100 pueden salir.
- CA-01.3 Usa **solo** el generador `rng` que recibe: dos generadores con la misma semilla
  producen la misma secuencia de secretos.

Archivo: `tests/features/hu01_secreto.feature`

---

## HU-02 · Interpretar lo que escribe el jugador
**Como** jugador **quiero** que el juego entienda el número que escribo y me avise si escribí
algo incorrecto **para** no perder intentos por errores de tecleo.

Función: `interpretar_intento(texto: str) -> int` en `juego.py`. Si el texto no es válido,
lanza `EntradaInvalida` (subclase de `ValueError`) cuyo `str(error)` es el aviso exacto
que verá el jugador.

Criterios de aceptación (reglas D3–D6 de `01-problema.md`):
- CA-02.1 Un entero entre 1 y 100 se acepta y se devuelve como `int`. Se ignoran los espacios
  en blanco alrededor y se aceptan ceros a la izquierda.
- CA-02.2 Lo que no tiene formato de entero (texto, vacío, decimal, `+5`, `4_2`, espacios en
  medio, dígitos no ASCII como `４２` o `²`) se rechaza con
  `Entrada inválida: escribe un número entero.`
- CA-02.3 Un entero fuera de 1–100, de cualquier tamaño, se rechaza con
  `Fuera de rango: el número debe estar entre 1 y 100.`
- CA-02.4 Ninguna entrada hace que la función lance otra excepción distinta de `EntradaInvalida`.

Archivos: `tests/features/hu02_entrada.feature` (aceptación) y `tests/test_juego.py`
(todos los casos límite).

> Trampas: `int("4_2")` → 42, `int("+5")` → 5, `int("４２")` → 42, `"²".isdigit()` → `True`
> pero `int("²")` falla, y `int()` falla con más de 4300 dígitos. `int()` solo no basta.

---

## HU-03 · Comparar y dar una pista
**Como** jugador **quiero** saber si el número secreto es mayor o menor que mi intento
**para** acercarme a la respuesta.

Función: `comparar(intento: int, secreto: int) -> Pista` en `juego.py`, con
`class Pista(Enum): MAYOR = "mayor"; MENOR = "menor"; CORRECTO = "correcto"`.
`Pista.MAYOR` significa "el número secreto es mayor que el intento". El `.feature` usa el
valor (`"mayor"`), es decir `Pista("mayor")`.

Criterios de aceptación:
- CA-03.1 Si el intento es menor que el secreto, devuelve `Pista.MAYOR`.
- CA-03.2 Si el intento es mayor que el secreto, devuelve `Pista.MENOR`.
- CA-03.3 Si son iguales, devuelve `Pista.CORRECTO`.

Archivo: `tests/features/hu03_pista.feature`

---

## HU-04 · Jugar una partida completa
**Como** jugador **quiero** seguir intentando con pistas hasta acertar y ver cuántos intentos
necesité **para** saber qué tan bien jugué.

Función en `consola.py`:
```python
def jugar(
    secreto: int,
    leer: Callable[[str], str] = input,
    escribir: Callable[[str], None] = print,
) -> int: ...
```
Pide cada número con `leer("Tu intento: ")`, muestra todo con `escribir(...)` (una línea por
llamada) y devuelve la cantidad de intentos. No usa `input` ni `print` directamente.

Criterios de aceptación:
- CA-04.1 Lo primero que hace es mostrar la bienvenida, antes de pedir el primer número.
- CA-04.2 Cada número se pide con `Tu intento: `.
- CA-04.3 Después de cada intento válido fallido muestra exactamente una pista correcta.
- CA-04.4 Las entradas inválidas y fuera de rango muestran solo su aviso (sin pista) y no cuentan.
- CA-04.5 Un número repetido sí cuenta.
- CA-04.6 Al acertar muestra `¡Correcto! El número era N. Lo adivinaste en K intentos.`
  (o `en 1 intento.`) y devuelve K.
- CA-04.7 La salida completa es **exactamente** la de los escenarios: sin líneas de más.

Archivo: `tests/features/hu04_partida.feature`

---

## HU-05 · Ejecutar el juego
**Como** jugador **quiero** arrancar el juego con un solo comando **para** jugar sin saber
cómo está hecho por dentro.

Funciones: `main() -> None` en `consola.py`, que hace `jugar(generar_secreto(random.Random()))`
y **no devuelve nada** (si devolviera los intentos, el comando `adivina` saldría con ese
número como código de error). `__main__.py` llama a `main()`.

Criterios de aceptación:
- CA-05.1 `python -m adivina_numero` inicia una partida (para jugar: `uv run python -m adivina_numero`).
- CA-05.2 El comando `adivina` inicia una partida (para jugar: `uv run adivina`).
- CA-05.3 Si el jugador escribe del 1 al 100 en orden, el juego muestra la bienvenida, termina
  con `¡Correcto! El número era N. Lo adivinaste en N intentos.` (`en 1 intento.` si N = 1)
  —el número de intentos es igual al secreto— y sale con código 0.

Archivo: `tests/features/hu05_ejecutar.feature`
