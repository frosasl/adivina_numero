# Adivina el número

Juego de consola en Python: el juego piensa un número secreto entre 1 y 100 y tú lo adivinas.
Después de cada intento te dice si el número secreto es mayor o menor, hasta que aciertes.

## Jugar
Necesitas [uv](https://docs.astral.sh/uv/).

```powershell
uv sync
uv run adivina
```
El juego funciona cuando la historia HU-05 está construida; antes termina con `NotImplementedError`.

## Desarrollo
- Definición del proyecto: [`docs/`](docs/) (empieza por `01-problema.md` y `03-historias.md`).
- Guía para trabajar en el repo (personas y agentes): [`AGENTS.md`](AGENTS.md).
- Verificación completa: `uv run python scripts/check.py`.
