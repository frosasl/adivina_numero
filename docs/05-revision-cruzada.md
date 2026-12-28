# 05 · Revisión cruzada

Revisión independiente de `01-problema.md`, `02-algoritmo.md`, `03-historias.md`,
`04-casos-de-prueba.md` y `tests/features/*.feature`, hecha antes de escribir código.

Lo marcado como **[verificado]** se comprobó copiando los `.feature` a un directorio temporal y
ejecutándolos con pytest-bdd 9.0.1 sobre CPython 3.14.6 en Windows (sin tocar el repo). Lo marcado
como **[verificar]** es una sospecha razonable que no se comprobó.

## Resolución (2026-12-28)
| Punto | Resolución |
|-------|------------|
| P1 andamiaje | (a) En la Preparación se crean los esqueletos con `NotImplementedError` y los *step definitions*. |
| P2 marca pendiente | Marca propia `pendiente` → `xfail(strict=True, raises=NotImplementedError)` en `conftest.py`; el Criterio de éxito exige que no quede ninguna (`04`, `01`). |
| P3 rango | (a) Una sola `EntradaInvalida`, el mensaje se lee con `str(e)`; el pseudocódigo usa un único `INTERPRETAR`. |
| P4 `leer`/`escribir` | (a) `leer("Tu intento: ")`; el falso registra los prompts; CA-04.1 y CA-04.2, CP-12. |
| P5 salida HU-04 | (a) Comparación exacta de toda la salida, bienvenida incluida (CA-04.7). |
| P6 espacios/dígitos | **Decisión del dueño:** solo dígitos ASCII; `４２`, `٤٢` y `²` son inválidos; un número enorme es fuera de rango. Espacios = lo que quita `str.strip()` (D3–D5). |
| P7 HU-05 | (a) `sys.executable -m` y `sysconfig.get_path("scripts")`; intentos == secreto (CA-05.3). |
| P8 signo `+` | **Decisión del dueño:** se mantiene el rechazo y se documenta el motivo (D6). |
| P9 Preparación | (a) Tabla P1–P5 en `01-problema.md`. |
| Inconsistencias 1–14 | Corregidas en `01`–`04` y en los `.feature`. |
| Riesgos 1–11 | Mitigaciones en las Notas de `04` y en el paso de Preparación (pytest-bdd ≥8, marcadores registrados, `[build-system]`, `uv` en el PATH del hook). |

## Preguntas abiertas (necesitan decisión del dueño del producto)

1. **¿Quién crea el andamiaje de pruebas y el esqueleto del paquete, y cuándo?**
   - **Por qué importa:** los `.feature` solos no generan ningún test. Hacen falta:
     - módulos de *step definitions* con `scenarios(...)`;
     - `tests/test_juego.py`, `scripts/check.py` y `pyproject.toml`, que hoy no existen.

     Además, si un módulo de pasos importa `adivina_numero.juego` y el paquete no existe, pytest
     da **error de colección** y corta toda la ejecución. Ese error no es un `xfail`
     **[verificado]**: `ModuleNotFoundError` → "Interrupted: 1 error during collection". Con
     mypy strict pasa lo mismo: los tests que importan funciones inexistentes dejan
     `check.py` en rojo desde el primer día.
   - **Dónde:** `04-casos-de-prueba.md` (intro, solo menciona features y `test_juego.py`), `03-historias.md` (intro), `01-problema.md` (Criterio de éxito).
   - **Opciones:**
     - (a) En la Preparación se crean los *step definitions* y un esqueleto de `juego.py` y `consola.py` con las firmas y `raise NotImplementedError`. El desarrollador solo rellena los cuerpos.
     - (b) Los *step definitions* importan el código dentro de cada función, no arriba del módulo. No hay esqueleto, pero mypy sigue necesitando que los módulos existan.
     - (c) Los *step definitions* y los tests de cada historia se escriben al empezar esa historia. Así no hay tests "pendientes", pero se pierde el "rojo antes de construir" para las historias siguientes.

2. **¿Cómo se marca una historia pendiente: `xfail` no estricto, estricto, o algo distinto?**
   - **Por qué importa:** la etiqueta `@xfail` se convierte en `pytest.mark.xfail` **no estricto** **[verificado]**. Eso tiene tres consecuencias:
     - Un escenario **sin ningún step definition** sale como XFAIL y la ejecución termina con código 0 **[verificado con hu01]**. Un paso mal escrito o sin implementar se esconde como "pendiente".
     - Si se olvida quitar la etiqueta a una historia terminada, sale XPASS con código 0 **[verificado]**. El "terminado" nunca se pone a prueba.
     - `04` (líneas 7–8) dice que la marca se quita al empezar cada historia, así que el verde mientras una historia está pendiente es intencionado. Lo que falla es que el Criterio de éxito de `01` y la definición de "terminada" de `03` se cumplen **aunque las etiquetas `@xfail` sigan puestas**, porque nada exige que se hayan quitado. "La palabra del desarrollador no basta" (`03`, intro) queda sin respaldo.
   - **Dónde:** `04-casos-de-prueba.md` líneas 7–8, `01-problema.md` Criterio de éxito, `03-historias.md` intro, y la línea 2 de cada `.feature`.
   - **Opciones:**
     - (a) `xfail_strict = true` en la configuración de pytest, para que un XPASS falle.
     - (b) Una etiqueta propia, p. ej. `@pendiente`, que un hook `pytest_bdd_apply_tag` convierta en `xfail(strict=True, raises=NotImplementedError)`. Así un paso faltante o una aserción equivocada sí se ven en rojo.
     - (c) Sin marcas: `check.py` ejecuta solo las historias ya empezadas, filtrando con `-m "hu01 or hu02"`.
     - (d) Dejarlo como está y añadir al Criterio de éxito "no queda ninguna etiqueta `@xfail`", comprobado por `check.py`.

3. **¿Dónde se valida el rango y cómo se distinguen los dos rechazos?**
   - **Por qué importa:** los documentos dicen cosas distintas sobre dónde se valida el rango:
     - El pseudocódigo y el diagrama de `02` validan el rango en el bucle, después de convertir a entero.
     - HU-02 (CA-02.3) y la tabla de `02` ("`interpretar_intento` → entero o `EntradaInvalida`") lo meten dentro de `interpretar_intento`.

     Tampoco está dicho:
     - si "fuera de rango" es la misma excepción `EntradaInvalida` con otro mensaje o una subclase (`FueraDeRango`);
     - cómo lee el test el mensaje: `str(e)`, `e.args[0]` o un atributo `e.mensaje`.

     Hay además una asimetría: según HU-02, los dos avisos de entrada viven en `juego.py`, dentro de la excepción. Los demás textos (bienvenida, pistas, victoria) viven en `consola.py`. No contradice `02` línea 70 (`juego.py` no lee ni escribe), pero reparte los mensajes exactos de `01` entre dos módulos.
   - **Dónde:** `02-algoritmo.md` (pseudocódigo líneas 26–32, tabla línea 65, línea 70), `03-historias.md` HU-02, `hu02_entrada.feature` paso "se rechaza con el mensaje".
   - **Opciones:**
     - (a) Una sola excepción `EntradaInvalida(mensaje)`, que el test lee con `str(e)`. Actualizar el pseudocódigo para que refleje una única validación.
     - (b) `FueraDeRango(EntradaInvalida)` como subclase, con el mensaje en la clase.
     - (c) `interpretar_intento` solo convierte a entero y el rango se valida en `jugar`. Entonces hay que mover CA-02.3 y CP-07/CP-10 a HU-04.

4. **¿Cuál es el contrato exacto de `leer` y `escribir`, y se verifica el texto `Tu intento: `?**
   - **Por qué importa:** quedan cuatro cosas sin decir:
     - Las firmas no están tipadas, y con mypy strict hay que fijarlas: `Callable[[str], str]` y `Callable[[str], None]`.
     - No se dice si el prompt se pasa como `leer("Tu intento: ")`, como hace `input`, o con `escribir`. El `leer` falso de los tests tiene que aceptar ese argumento o no.
     - Ningún escenario ni CP comprueba `Tu intento: `. Es un mensaje "exacto" de `01` que puede quedar mal sin que nada falle.
     - "Bienvenida al empezar" no comprueba que la bienvenida salga **antes** de la primera lectura. Para eso los dos falsos tendrían que compartir un registro.
   - **Dónde:** `01-problema.md` tabla de mensajes, `03-historias.md` HU-04, `04-casos-de-prueba.md` Notas, `hu04_partida.feature`.
   - **Opciones:**
     - (a) `leer(prompt: str) -> str`. El falso registra los prompts recibidos y se añade un CA/CP que exige `Tu intento: ` antes de cada lectura.
     - (b) El prompt se pasa por `escribir`, y `leer` no recibe argumentos.
     - (c) Declarar el prompt fuera de verificación y quitarlo de "mensajes exactos".

5. **En HU-04, ¿la salida se compara como secuencia exacta o como subsecuencia?**
   - **Por qué importa:** el comentario "puede haber otras entre ellas" significa que esas líneas solo tienen que aparecer en ese orden. Así no se detecta:
     - una pista extra, p. ej. `mayor` y `menor` a la vez;
     - una pista mostrada tras una entrada inválida;
     - una pista mostrada justo antes de `¡Correcto!`;
     - una bienvenida repetida en cada vuelta.

     Se verifican la presencia, el orden y el número de intentos devuelto, pero no la **ausencia** de líneas sobrantes. Esa parte de CA-04.2 y CA-04.5 queda sin verificar.
   - **Dónde:** `hu04_partida.feature` línea 8 y pasos "el juego muestra:".
   - **Opciones:**
     - (a) Comparación exacta de todo lo escrito con `escribir`, bienvenida incluida.
     - (b) Comparación exacta excluyendo solo la bienvenida.
     - (c) Mantener la subsecuencia y añadir comprobaciones de que ciertas líneas **no** aparecen, p. ej. el número de pistas igual al de intentos fallidos.

6. **¿Qué cuenta como "espacio" y como "dígito" en D5? ¿Y un número enorme?**
   - **Por qué importa:**
     - D5 dice "espacios", pero CP-08 acepta `\t8\n`. `str.strip()` también quita el espacio duro (NBSP) y U+3000 **[verificado]**.
     - D5 dice "solo dígitos `0-9`", pero:
       - `int("４２")` (ancho completo) y `int("٤٢")` (arábigo) devuelven 42 **[verificado]**, así que una implementación basada en `int()` los aceptaría;
       - `"²".isdigit()` es `True`, pero `int("²")` lanza `ValueError` **[verificado]**, así que una validación con `isdigit()` + `int()` rompe el juego.
     - Un número de más de 4300 dígitos lanza `ValueError` ("Exceeds the limit (4300 digits)") **[verificado]**. Por D4 sería "fuera de rango", pero lo más probable es que acabe como "entrada inválida" o como un fallo.
   - **Dónde:** `01-problema.md` D3–D5, `04-casos-de-prueba.md` CP-08 a CP-10.
   - **Opciones:**
     - (a) Fijar "espacio en blanco = cualquier carácter que quite `str.strip()`" y "dígito = solo ASCII `0-9`". Para un número enorme, "fuera de rango". Añadir los casos (ver Inconsistencia 6).
     - (b) Limitar los espacios a espacio, tab y salto de línea.
     - (c) Declarar estos casos fuera de alcance de forma explícita.

7. **En HU-05, ¿qué lanza exactamente el test y qué demuestra?**
   - **Por qué importa:** los criterios y los casos no piden lo mismo:
     - CA-05.1 y CA-05.2 hablan de `uv run python -m ...` y `uv run adivina`;
     - CP-17 y CP-18 dicen `python -m adivina_numero` y "comando `adivina`";
     - el `.feature` no lo concreta.

     Llamar a `uv run` desde dentro de pytest es lento y puede volver a sincronizar o bloquear el entorno virtual en Windows. Usar `sys.executable -m` y el `.exe` de `Scripts` no prueba `uv run`. Por otro lado, "sea cual sea el secreto" (CA-05.3) no se demuestra con una sola ejecución de secreto aleatorio.
   - **Dónde:** `03-historias.md` HU-05, `04-casos-de-prueba.md` CP-17/18, `hu05_ejecutar.feature`.
   - **Opciones:**
     - (a) El test usa `sys.executable -m adivina_numero` y el ejecutable de `sysconfig.get_path("scripts")`, y los CA se reescriben sin `uv run`.
     - (b) Mantener `uv run` y aceptar que el test es lento.
     - (c) Además, un test unitario de `main()` con `random.Random` sustituido, para cubrir los secretos 1 y 100.

8. **¿Es correcto que `+5` dé "Entrada inválida: escribe un número entero." y `-5` dé "Fuera de rango"?**
   - **Por qué importa:** para el jugador, `+5` *es* un entero, así que el aviso es engañoso. Es la única asimetría de D3/D5, y es fácil que un implementador la "arregle" sin querer.
   - **Dónde:** `01-problema.md` D3 y D5, CP-09.
   - **Opciones:**
     - (a) Mantenerla (decisión actual) y documentar el motivo.
     - (b) Aceptar el signo `+`.
     - (c) Mantener el rechazo pero con un mensaje específico.

9. **¿Dónde quedan registradas las decisiones de Preparación?**
   - **Por qué importa:** las respuestas sobre git solo local, la sustitución del CI ("Ambos") y uv + pytest + ruff + mypy no aparecen en ningún documento. `01` exige `scripts/check.py` en verde, pero nadie define qué ejecuta ni en qué orden, ni cómo se dispara en cada cambio.
   - **Dónde:** `01-problema.md` (tabla de decisiones y Criterio de éxito).
   - **Opciones:**
     - (a) Añadir filas D12 en adelante a `01`.
     - (b) Crear un documento de Preparación propio con el contenido de `check.py`: `ruff format --check`, `ruff check`, `mypy --strict`, `pytest`.

## Inconsistencias o errores

1. **El pseudocódigo valida el rango en otro sitio que HU-02.**
   - **Dónde:** `02-algoritmo.md` (pseudocódigo y diagrama frente a la tabla de la línea 65), `03-historias.md` CA-02.3.
   - **El fallo:** el detalle está en la Pregunta 3.
   - **Corrección:** unificar según lo que se decida allí. Si el rango va en `interpretar_intento`, el pseudocódigo y el diagrama deberían mostrar un único paso `interpretar` que devuelve un número o un aviso.

2. **`main()` no tiene tipo de retorno definido y puede romper CP-18.**
   - **Dónde:** `03-historias.md` HU-05.
   - **El fallo:** el lanzador que genera `[project.scripts]` hace `sys.exit(main())`. Si `main()` devuelve lo que devuelve `jugar` (los intentos), el código de salida de `adivina` será ese número. CP-18 falla y CP-17 pasa, porque `__main__.py` normalmente ignora el valor.
   - **Corrección:** fijar `main() -> None`. Aclarar también que `main()` obtiene el secreto con `generar_secreto(random.Random())` y no llamando directamente a `random.Random()`, para que HU-01 se use de verdad.

3. **La verificación de HU-05 es demasiado débil.**
   - **Dónde:** `hu05_ejecutar.feature`, CP-17/18.
   - **El fallo:** "La salida contiene `¡Correcto!`" la cumple un programa que imprime `¡Correcto!` y sale, o un `main()` con el secreto fijo.
   - **Corrección:** al escribir 1..100 en orden, el número de intentos **es igual** al secreto. Se puede exigir que coincida con la expresión regular `El número era (\d+)\. Lo adivinaste en \1 intentos?\.`, y que aparezca la bienvenida.

4. **HU-04 tiene casos sin cubrir.**
   - **Dónde:** `hu04_partida.feature`, CP-12 a CP-16.
   - **El fallo:** todos los escenarios usan el secreto 42, y faltan estos casos:
     - K = 2;
     - una entrada inválida **entre** intentos válidos, p. ej. `50`, `abc`, `42` → 2 intentos y sin pista tras `abc`;
     - secretos en los extremos 1 y 100;
     - entrada válida con espacios dentro de la partida, p. ej. ` 42 `.
   - **Corrección:** añadir al menos el caso intercalado y uno con secreto 1 o 100.

5. **CP-03 verifica CA-01.3 de forma débil.**
   - **Dónde:** `hu01_secreto.feature` escenario 3, `04-casos-de-prueba.md` CP-03.
   - **El fallo:** si `generar_secreto` ignora `rng` y usa el `random` global, dos llamadas coinciden el 1 % de las veces, y entonces el test pasa por casualidad. CP-01 y CP-02 tampoco lo detectan, porque cualquier fuente aleatoria cumple el rango.
   - **Corrección:** comparar las secuencias de 20 secretos de dos generadores con semilla 7, o pasar un `Random` espía que registre que se le llamó.

6. **A CP-08 a CP-10 les faltan casos de D5 que una implementación ingenua falla.**
   - **Dónde:** `04-casos-de-prueba.md`.
   - **Corrección:** añadir, según lo que se decida en la Pregunta 6:
     - inválidos: `４２`, `٤٢`, `²` (este último **rompe** el juego si se valida con `isdigit()`), `-`, `- 5`, `4\n2` (salto de línea en medio);
     - fuera de rango: `-0`, `000`, y una cadena de 5000 dígitos;
     - válido: `0100` → 100, que confirma los ceros a la izquierda en el extremo superior.

7. **El pseudocódigo deja `numero` sin definir cuando la entrada es inválida.**
   - **Dónde:** `02-algoritmo.md` líneas 24–38.
   - **El fallo:** `CONTINUAR` dentro de `REPETIR … HASTA QUE numero = secreto` salta a la condición. Si la primera entrada es inválida, `numero` todavía no tiene valor.
   - **Corrección:** usar `MIENTRAS VERDADERO … SI numero = secreto ENTONCES SALIR`, o inicializar `numero`.

8. **No está descrito cómo se marca `xfail` en `tests/test_juego.py`.**
   - **Dónde:** `04-casos-de-prueba.md` líneas 7–8.
   - **El fallo:** las etiquetas Gherkin solo se aplican a los escenarios. CP-08 a CP-10 necesitan su propio mecanismo y no está descrito.
   - **Corrección:** usar `pytestmark = [pytest.mark.hu02, pytest.mark.xfail(...)]` en el módulo, o lo que se decida en la Pregunta 2.

9. **El pseudocódigo imprime literalmente `intento(s)`.**
   - **Dónde:** `02-algoritmo.md` línea 39.
   - **El fallo:** contradice D9 y CA-04.4.
   - **Corrección:** `SI intentos = 1 ENTONCES palabra ← "intento" SINO palabra ← "intentos"`.

10. **D5 dice "espacios" pero CP-08 usa tab y salto de línea.**
    - **Dónde:** `01-problema.md` D5 frente a CP-08 (`\t8\n`).
    - **Corrección:** decir "espacios en blanco (espacio, tab, saltos de línea)" o lo que se decida en la Pregunta 6.

11. **La intro de `03` dice que cada historia tiene tests en `test_juego.py`.**
    - **Dónde:** `03-historias.md` líneas 4–6.
    - **El fallo:** "terminada cuando todos sus escenarios y tests (`tests/test_juego.py`) pasan" sugiere que todas las historias tienen tests allí, pero solo HU-02 los tiene.
    - **Corrección:** "…y, en HU-02, los tests de `tests/test_juego.py`".

12. **No está definida la correspondencia entre la pista del `.feature` y el enum `Pista`.**
    - **Dónde:** `hu03_pista.feature`, `03-historias.md` HU-03.
    - **El fallo:** el `.feature` usa `"mayor"`, `"menor"` y `"correcto"`, pero no se dice cómo se pasa de esos textos a `Pista`.
    - **Corrección:** fijarlo en HU-03, p. ej. `class Pista(Enum): MAYOR = "mayor"; MENOR = "menor"; CORRECTO = "correcto"`, o comparar por nombre.

13. **Hay casos repetidos.**
    - **Dónde:** `04-casos-de-prueba.md`.
    - **El fallo:**
      - CP-04 (`42`) ya está dentro de CP-08;
      - CP-06 (`abc`) ya está dentro de CP-09;
      - CP-05 y el ` 42 ` de CP-08 prueban lo mismo;
      - CP-12 y CP-13 usan exactamente la misma entrada.
    - **Corrección:** se puede aceptar a propósito (aceptación frente a casos límite), pero conviene decirlo en `04`, o quitar esas entradas de `test_juego.py`.

14. **Los pasos `Dado` no siguen un mismo patrón.**
    - **Dónde:** `hu01_secreto.feature` línea 17, frente a "Dado que …" en el resto.
    - **El fallo:** "Dado dos generadores" no sigue el patrón "Dado que …". La palabra clave correcta en español sería `Dados`. Es cosmético, pero obliga a escribir *step definitions* con y sin "que" (ver Riesgo 2).
    - **Corrección:** unificar la redacción en todos los `.feature`.

## Riesgos técnicos

1. **Fallos de colección y `xfail` que esconden errores.** Detalle en las Preguntas 1 y 2. Lo que añade este punto:
   - Un error de colección por un import que falta **[verificado]** interrumpe también las historias ya terminadas.
   - Un `xfail` sin `raises=` también trata como "pendiente" un `TypeError` por una firma equivocada o un fallo del propio test.

2. **Versión de pytest-bdd y detalles del parser.**
   - Con pytest-bdd 9.0.1 funcionan `# language: es`, "Característica", "Esquema del escenario", "Ejemplos", las tablas de datos y las etiquetas convertidas en marcas **[verificado]**.
   - Las versiones anteriores a la 8 usaban un parser propio, sin idiomas ni tablas **[verificar]**. Conviene fijar `pytest-bdd>=8` en `pyproject.toml`.
   - La palabra clave es solo `Dado`, así que el texto del paso queda como `que el número secreto es 42` **[verificado]**. Los *step definitions* deben incluir "que".
   - Las celdas de las tablas Gherkin se recortan **[verificado: `| 42      |` llega como `42`]**, así que no se puede expresar una entrada con espacios en una tabla de HU-04. En cambio, las cadenas entre comillas de HU-02 sí conservan los espacios con `parsers.parse('el jugador escribe "{texto}"')`: `"  7  "` llega intacto **[verificado]**.

3. **Codificación en Windows.**
   - En esta máquina, Python 3.14 trabaja con `utf8_mode = 0`, codificación local `cp1252` y `sys.stdout` en `cp1252` cuando la salida está redirigida **[verificado]**. El modo UTF-8 por defecto (PEP 686) llega en 3.15, no en 3.14.
   - `PYTHONIOENCODING=utf-8` solo afecta al proceso hijo. El proceso padre debe hacer `subprocess.run(..., encoding="utf-8")`, porque `text=True` decodificaría en cp1252 y `¡Correcto!` no coincidiría.
   - El `env` del hijo debe partir de `os.environ` y añadir la variable. Un `env` con solo `PYTHONIOENCODING` deja fuera `SYSTEMROOT` y otras variables que Python necesita en Windows **[verificar]**.
   - Los nombres de test con acentos salen con caracteres corruptos en consolas redirigidas **[verificado]**. Es cosmético, pero vuelve frágil filtrar con `-k`.

4. **Tests que se cuelgan.**
   - El `leer` falso "falla si se le piden más entradas". Si lanza una `Exception` normal, un `try/except Exception` o un `except:` desnudo en `jugar` (muy típico al validar con `int()`) se la traga y el bucle no termina nunca.
   - Mitigación: que el falso lance una subclase de `BaseException`, añadir `pytest-timeout` y usar `subprocess.run(timeout=...)` en HU-05. Si `jugar` atrapa `EOFError`, el subproceso también se colgaría.

5. **Empaquetado con estructura `src/`.**
   - Sin `[build-system]` en `pyproject.toml`, uv trata el proyecto como "virtual" y no lo instala **[verificar con la versión de uv usada]**. Entonces no existen `python -m adivina_numero` ni `adivina.exe`, y los tests no pueden importar el paquete salvo con `pythonpath = ["src"]`.
   - `adivina.exe` vive en `.venv\Scripts`, que solo está en el `PATH` bajo `uv run`. Desde un IDE, `shutil.which("adivina")` puede devolver `None`. Es mejor `sysconfig.get_path("scripts")`.
   - En Windows, un `.exe` en uso podría impedir que `uv sync` lo reinstale **[verificar]**.

6. **Marcas sin registrar.**
   - `hu01` a `hu05` generan `PytestUnknownMarkWarning` **[verificado]**.
   - Con `--strict-markers` o `filterwarnings = ["error"]` pasan a ser errores.
   - Mitigación: registrarlas en `[tool.pytest.ini_options] markers`.

7. **Pasos compartidos entre features.**
   - `que el número secreto es …` aparece en hu03 y hu04.
   - `el jugador escribe …` aparece en hu02, con comillas; en hu04, con `:` y una tabla; y en hu05, con texto libre.
   - Si se definen en `conftest.py` con patrones amplios (`el jugador escribe {x}`), pueden capturar el paso equivocado.
   - `la partida termina con 1 intento` y `… 3 intentos` necesitan una expresión regular `intentos?` o dos pasos.
   - Hay que decidir si los pasos van en `conftest.py` o en cada módulo, y usar patrones completos.

8. **mypy strict sobre los tests.**
   - Todas las funciones de paso necesitan anotaciones completas. La tabla de datos es `list[list[str]]`, y los fixtures devueltos por `target_fixture` necesitan tipos.
   - Los decoradores de pytest-bdd 9.0.1 pasan `mypy --strict` sin errores **[verificado]**.
   - `input` y `print` encajan como valores por defecto de `Callable[[str], str]` y `Callable[[str], None]` **[verificado]**.

9. **Resultados aleatorios que dependen de la implementación.**
   - CP-01 y CP-02 son deterministas para una implementación dada. Que 2000 semillas no saquen nunca el 1 tiene una probabilidad de unos 2·10⁻⁹.
   - Pero `randint`, `randrange` y `choice` producen secuencias distintas. No hay que fijar nunca en un test el valor esperado de `Random(7)`, porque ataría el test a una implementación concreta.

10. **Hooks de git en Windows (si el sustituto del CI usa un hook).**
    - `.git/hooks` no se versiona: hay que configurar `core.hooksPath`.
    - Git for Windows ejecuta los hooks con `sh`, así que `uv` tiene que estar en el `PATH` de ese entorno. No siempre lo está cuando se hace commit desde un IDE.
    - Lo que se eligió con "Ambos" no está documentado (ver Pregunta 9).

11. **Compatibilidad de las herramientas con Python 3.14.**
    - pytest-bdd 9.0.1 y mypy funcionan en 3.14.6 **[verificado]**.
    - Conviene fijar ruff, mypy, pytest y pytest-bdd en `uv.lock`, y ejecutar `check.py` vacío como primera prueba de humo de la Preparación.
