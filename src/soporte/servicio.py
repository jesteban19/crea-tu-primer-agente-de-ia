"""Casos de uso del soporte: funciones y clases con type hints."""

import logging
from datetime import date, timedelta

from .errores import PedidoNoEncontradoError
from .modelos import EstadoPedido, Pedido
from .repositorio import RepositorioPedidos

log = logging.getLogger(__name__)

DIAS_PARA_DEVOLVER = 30


class ServicioPedidos:
    def __init__(self, repo: RepositorioPedidos) -> None:
        self.repo = repo

    def buscar(self, pedido_id: str) -> Pedido:
        pedido = self.repo.obtener(pedido_id.strip().upper())
        if pedido is None:
            log.info("Pedido no encontrado: %s", pedido_id)
            raise PedidoNoEncontradoError(pedido_id)
        return pedido

    def de_cliente(self, correo: str) -> list[Pedido]:
        pedidos = [p for p in self.repo.listar() if p.cliente == correo.strip().lower()]
        return sorted(pedidos, key=lambda p: p.fecha, reverse=True)

    def puede_devolverse(self, pedido: Pedido, hoy: date | None = None) -> bool:
        hoy = hoy or date.today()
        entregado = pedido.estado is EstadoPedido.ENTREGADO
        a_tiempo = hoy - pedido.fecha <= timedelta(days=DIAS_PARA_DEVOLVER)
        log.debug("Devolución de %s: entregado=%s a_tiempo=%s", pedido.id, entregado, a_tiempo)
        return entregado and a_tiempo

    def resumen(self) -> dict[str, int]:
        conteo = {estado.value: 0 for estado in EstadoPedido}
        for pedido in self.repo.listar():
            conteo[pedido.estado.value] += 1
        return conteo
