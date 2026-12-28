# 01 · Definición del problema

## Objetivo de la práctica
Crear en Python un juego de consola "Adivina el número", identificando primero el algoritmo
(los pasos a seguir) y después programándolo.

Además, la práctica sirve para aplicar el flujo de **Ingeniería Agéntica**:
Definir → Preparar → Construir → Revisar → Aprender.
La Definición y la Preparación se hacen con apoyo de un agente; **la Construcción la hace el
desarrollador** guiándose por las historias de usuario y los tests.

## Descripción del juego
1. El juego elige en secreto un número entero al azar entre **1 y 100** (ambos incluidos).
2. El jugador teclea un número.
3. Si acierta, el juego muestra el número secreto y cuántos intentos necesitó, y termina.
4. Si no acierta, el juego le da una pista: el número secreto es **mayor** o **menor** que el
   que escribió, y vuelve al paso 2.

## Reglas del juego
| # | Tema | Decisión |
|---|------|----------|
| D1 | Rango | 1 a 100, ambos extremos posibles. |
| D2 | Intentos | Ilimitados: la partida solo termina al acertar. |
| D3 | Formato aceptado | Un signo `-` opcional seguido de uno o más dígitos ASCII `0-9`, y nada más. Se ignoran los espacios en blanco alrededor (todo lo que quita `str.strip()`: espacio, tab, saltos de línea). Los ceros a la izquierda se aceptan (`007` → 7, `0100` → 100). |
| D4 | Entrada inválida | Todo lo que no cumple D3 se rechaza con el aviso de **entrada inválida**: texto, vacío, decimales (`4.5`, `4,5`), `4_2`, espacios en medio, `+5`, y dígitos de otros alfabetos (`４２`, `٤٢`, `²`). Se vuelve a pedir el número y **no cuenta** como intento. |
| D5 | Fuera de rango | Un entero que cumple D3 pero es menor que 1 o mayor que 100 (`0`, `-5`, `101`, también uno de miles de dígitos) se rechaza con el aviso de **fuera de rango**, distinto del anterior. **No cuenta**. |
| D6 | Signo `+` | Se rechaza a propósito (D4): el formato es "solo dígitos, con `-` opcional". El `-` se admite para que `-5` reciba el aviso más útil (fuera de rango). |
| D7 | Números repetidos | Cuentan como un intento normal. |
| D8 | Salir antes de acertar | No hay forma de rendirse; el juego termina solo al acertar. |
| D9 | Al terminar | El programa termina (no pregunta "¿jugar otra vez?"). |
| D10 | Mensaje final | Singular/plural correcto: "1 intento", "N intentos". |
| D11 | Idioma | Todos los mensajes en español. |
| D12 | Modo depuración | No hay; la verificación se hace con tests. |

## Mensajes del juego
| Momento | Mensaje exacto | Lo produce |
|---------|----------------|------------|
| Inicio | `¡Adivina el número! Estoy pensando en un número entre 1 y 100.` | `consola.py` |
| Pedir número | `Tu intento: ` (con un espacio al final; es el texto que recibe `leer`) | `consola.py` |
| Entrada inválida | `Entrada inválida: escribe un número entero.` | `juego.py` (mensaje de `EntradaInvalida`) |
| Fuera de rango | `Fuera de rango: el número debe estar entre 1 y 100.` | `juego.py` (mensaje de `EntradaInvalida`) |
| Pista mayor | `El número secreto es mayor.` | `consola.py` |
| Pista menor | `El número secreto es menor.` | `consola.py` |
| Victoria | `¡Correcto! El número era 42. Lo adivinaste en 3 intentos.` (o `en 1 intento.`) | `consola.py` |

## Decisiones de Preparación (entorno de trabajo)
| # | Tema | Decisión |
|---|------|----------|
| P1 | Control de versiones | git solo local, rama `main`; sin GitHub. |
| P2 | Herramientas | uv, pytest, pytest-bdd (≥8), pytest-timeout, ruff, mypy `--strict`. |
| P3 | Verificación | Un comando, `uv run python scripts/check.py`: `ruff format --check`, `ruff check`, `mypy`, `pytest`. |
| P4 | Sustituto del CI | El mismo comando a mano **y** en un hook `pre-commit` versionado en `.githooks/` (`core.hooksPath`). |
| P5 | Historias pendientes | Esqueletos con `raise NotImplementedError` y tests marcados como pendientes (ver `04`). |

## Fuera de alcance (por ahora)
- Ctrl+C o fin de la entrada (EOF) terminan el programa con el traceback de Python.
- Niveles de dificultad, límite de intentos, récords, jugar otra vez, interfaz gráfica.

## Criterio de éxito
- Las cinco historias de `03-historias.md` están implementadas.
- **No queda ninguna marca de pendiente** (`@pendiente` en los `.feature`, `pendiente` en
  `tests/test_juego.py`).
- `uv run python scripts/check.py` termina en verde.
