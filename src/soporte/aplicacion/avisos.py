"""Caso de uso: avisar a varios clientes a la vez (async)."""

import asyncio

from ..dominio.modelos import Pedido
from .puertos import Notificador


async def avisar_a_todos(pedidos: list[Pedido], notificar: Notificador) -> list[str]:
    # gather lanza todas las corrutinas y espera a que terminen juntas.
    return list(await asyncio.gather(*(notificar(p) for p in pedidos)))
