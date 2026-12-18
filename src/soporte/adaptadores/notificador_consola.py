"""Adaptador: avisos impresos en la consola (en producción: correo, SMS…)."""

import asyncio

from ..dominio.modelos import Pedido


async def notificar_por_consola(pedido: Pedido) -> str:
    await asyncio.sleep(0.01)  # simula una llamada lenta
    return f"Aviso a {pedido.cliente}: tu pedido {pedido.id} está {pedido.estado}"
