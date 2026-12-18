"""Punto de entrada: el comando `soporte`."""

from .config import nombre_tienda


def saludo(tienda: str) -> str:
    return f"Hola, soy el asistente de soporte de {tienda}. ¿En qué te ayudo?"


def main() -> int:
    print(saludo(nombre_tienda()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
