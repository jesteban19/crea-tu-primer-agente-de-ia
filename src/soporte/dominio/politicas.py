"""Políticas del negocio como funciones puras: fáciles de leer y de probar."""

from datetime import date, timedelta

from .modelos import EstadoPedido, Pedido

DIAS_PARA_DEVOLVER = 30


def puede_devolverse(pedido: Pedido, hoy: date) -> bool:
    entregado = pedido.estado is EstadoPedido.ENTREGADO
    return entregado and hoy - pedido.fecha <= timedelta(days=DIAS_PARA_DEVOLVER)
