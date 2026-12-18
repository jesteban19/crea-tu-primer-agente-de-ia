"""Punto de entrada: el comando `soporte`."""

import argparse
import asyncio
from pathlib import Path

from .config import nombre_tienda
from .errores import SoporteError
from .notificaciones import avisar_a_todos, notificar_por_consola
from .repositorio import RepositorioJson
from .servicio import ServicioPedidos

DATOS = Path("datos/pedidos.json")


def saludo(tienda: str) -> str:
    return f"Hola, soy el asistente de soporte de {tienda}. ¿En qué te ayudo?"


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="soporte")
    sub = parser.add_subparsers(dest="comando")
    pedido = sub.add_parser("pedido", help="Muestra un pedido")
    pedido.add_argument("id")
    cliente = sub.add_parser("cliente", help="Pedidos de un cliente")
    cliente.add_argument("correo")
    sub.add_parser("avisar", help="Avisa a los clientes con pedidos enviados")
    return parser


def main(argv: list[str] | None = None, datos: Path = DATOS) -> int:
    args = construir_parser().parse_args(argv)
    servicio = ServicioPedidos(RepositorioJson(datos))
    try:
        if args.comando == "pedido":
            p = servicio.buscar(args.id)
            print(f"{p.id} · {p.estado} · {p.total:.2f} USD · {p.fecha}")
        elif args.comando == "cliente":
            for p in servicio.de_cliente(args.correo):
                print(f"{p.id} · {p.estado} · {p.total:.2f} USD")
        elif args.comando == "avisar":
            enviados = [p for p in servicio.repo.listar() if p.estado == "enviado"]
            for linea in asyncio.run(avisar_a_todos(enviados, notificar_por_consola)):
                print(linea)
        else:
            print(saludo(nombre_tienda()))
    except SoporteError as e:
        print(f"Error: {e}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
