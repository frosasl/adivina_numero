# 02 · Algoritmo

## Pasos en lenguaje natural
1. Elegir un número secreto al azar entre 1 y 100.
2. Poner el contador de intentos en 0.
3. Mostrar el mensaje de bienvenida.
4. Pedir al jugador que escriba un número.
5. Interpretar lo que escribió:
   - Si no tiene formato de entero → avisar "entrada inválida" y volver al paso 4 (no cuenta).
   - Si es un entero fuera de 1–100 → avisar "fuera de rango" y volver al paso 4 (no cuenta).
6. Sumar 1 al contador de intentos.
7. Comparar el intento con el número secreto:
   - Si el secreto es mayor → decir "El número secreto es mayor." y volver al paso 4.
   - Si el secreto es menor → decir "El número secreto es menor." y volver al paso 4.
   - Si son iguales → ir al paso 8.
8. Mostrar el número secreto y la cantidad de intentos ("intento" si es 1, "intentos" si no).
   Terminar.

## Pseudocódigo
```text
INICIO
  secreto ← aleatorio entero entre 1 y 100
  intentos ← 0
  MOSTRAR "¡Adivina el número! Estoy pensando en un número entre 1 y 100."
  MIENTRAS VERDADERO
    texto ← LEER "Tu intento: "
    resultado ← INTERPRETAR(texto)        // un número válido o un aviso
    SI resultado es un aviso ENTONCES
      MOSTRAR aviso                       // "Entrada inválida…" o "Fuera de rango…"
      CONTINUAR                           // vuelve a pedir; no cuenta
    numero ← resultado
    intentos ← intentos + 1
    SI numero < secreto ENTONCES
      MOSTRAR "El número secreto es mayor."
    SINO SI numero > secreto ENTONCES
      MOSTRAR "El número secreto es menor."
    SINO
      SALIR DEL CICLO
  FIN MIENTRAS
  SI intentos = 1 ENTONCES palabra ← "intento" SINO palabra ← "intentos"
  MOSTRAR "¡Correcto! El número era ", secreto, ". Lo adivinaste en ", intentos, " ", palabra, "."
FIN

INTERPRETAR(texto):
  limpio ← texto sin espacios en blanco al inicio ni al final
  SI limpio no es: un "-" opcional + uno o más dígitos 0-9 ENTONCES
    DEVOLVER aviso "Entrada inválida: escribe un número entero."
  SI limpio representa un número < 1 o > 100 ENTONCES
    DEVOLVER aviso "Fuera de rango: el número debe estar entre 1 y 100."
  DEVOLVER el número
```

## Diagrama de flujo
```mermaid
flowchart TD
    A([Inicio]) --> B[secreto = aleatorio 1..100<br/>intentos = 0]
    B --> C[/Mostrar bienvenida/]
    C --> D[/Leer con 'Tu intento: '/]
    D --> E{Interpretar}
    E -- formato no válido --> F[/Entrada inválida/] --> D
    E -- fuera de 1..100 --> H[/Fuera de rango/] --> D
    E -- número válido --> I[intentos = intentos + 1]
    I --> J{Comparar con secreto}
    J -- intento < secreto --> K[/El secreto es mayor/] --> D
    J -- intento > secreto --> L[/El secreto es menor/] --> D
    J -- igual --> M[/¡Correcto! número e intento o intentos/]
    M --> N([Fin])
```

## Cómo se reparte en el código
| Paso | Función | Archivo |
|------|---------|---------|
| 1 | `generar_secreto(rng)` | `src/adivina_numero/juego.py` |
| 5 | `interpretar_intento(texto)` → `int`, o lanza `EntradaInvalida(mensaje)` | `src/adivina_numero/juego.py` |
| 7 | `comparar(intento, secreto)` → `Pista` | `src/adivina_numero/juego.py` |
| 2–8 | `jugar(secreto, leer, escribir)` → intentos | `src/adivina_numero/consola.py` |
| todo | `main()` = `jugar(generar_secreto(random.Random()))` | `src/adivina_numero/consola.py` |

`juego.py` no lee ni escribe en pantalla: solo calcula. Los dos avisos de entrada viajan como
mensaje de la excepción `EntradaInvalida`, y `consola.py` los muestra con `str(error)`.
`consola.py` se encarga de toda la entrada/salida. Así cada parte se puede probar por separado.
