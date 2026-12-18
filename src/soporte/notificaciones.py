"""async/await: avisar a varios clientes a la vez sin esperar uno por uno."""

import asyncio
from collections.abc import Awaitable, Callable

from .modelos import Pedido

Notificador = Callable[[Pedido], Awaitable[str]]


async def notificar_por_consola(pedido: Pedido) -> str:
    await asyncio.sleep(0.01)  # simula una llamada lenta: correo, SMS, API
    return f"Aviso a {pedido.cliente}: tu pedido {pedido.id} está {pedido.estado}"


async def avisar_a_todos(pedidos: list[Pedido], notificar: Notificador) -> list[str]:
    # gather lanza todas las corrutinas y espera a que terminen juntas.
    return list(await asyncio.gather(*(notificar(p) for p in pedidos)))
