# Juego de adivina el número
Inicialmente se hizo el juego sin historias de usuario y sin utilizar el proceso de la [**ingeniería agéntica**](https://www.youtube.com/live/FlBHb5wTtTU?si=Mypr3q6T1DxHfl7_)

Me pareció buena idea, mezclar el concepto de la **ingeniería agéntica** para esta práctica, definiendo primero el problema, generar historias de usuario e implementarlo mediante **TDD**, con mi tutor como navegante y yo como conductor.

## El algoritmo inicial
1. Genero al azar un número del 1 al 100
2. Guarda el número en memoria (variable) e inicializa el número de intentos en cero
3. Pregunto al usuario que adivine el número y lo guardo en memoria temporal (variable)
4. Incremento el número de intentos y verifica respuesta
5. El usuario adivina el número, continua con el paso 9.
6. El usuario no adivina el número y da pista al usuario
7. Si el número es menor, le indico al usuario que le número es menor y continua con el paso 3.
8. Si el número es mayor, le indico al usuario que el número es mayor y continua con el paso 3.
9. Felicito al usuario y le digo que ha adivinado el número, imprimo el número generado y el número de intentos
10. Termina el programa/juego

## Código Legacy
```python
import random

VALOR_MINIMO: int = 1
VALOR_MAXIMO: int = 100

numero_jugador: int = 0
# Genera un número aleatorio entre VALOR_MINIMO y VALOR_MAXIMO
randomize = random.Random()
numero_secreto: int = randomize.randint(VALOR_MINIMO, VALOR_MAXIMO)
intentos: int = 0

print(f"Adivina el número secreto: es un numero entre {VALOR_MINIMO} y {VALOR_MAXIMO}")
while numero_jugador != numero_secreto:
    try:
        numero_jugador = int(input("Escribe tu número:"))

        if numero_jugador not in range(VALOR_MINIMO, VALOR_MAXIMO + 1):
            raise RuntimeError(
                f"{numero_jugador} fuera del rango permitido: {VALOR_MINIMO}..{VALOR_MAXIMO}"
            )
    except ValueError:
        print("No es un número entero")
    except RuntimeError as _error:
        print(_error.args)
    else:
        intentos += 1

        if numero_jugador == numero_secreto:
            print(
                f"¡Felicidades has adivinado el número secreto! el número secreto fue:{numero_secreto} y te ha tomado {intentos} intento(s)"
            )
        elif numero_jugador > numero_secreto:
            print(f"El numero secreto es menor a {numero_jugador}")
        else:
            print(f"El numero secreto es mayor a {numero_jugador}")
```