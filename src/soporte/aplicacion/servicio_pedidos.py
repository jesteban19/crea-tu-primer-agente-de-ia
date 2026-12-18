"""Caso de uso: consultar pedidos. Depende del puerto, no del archivo JSON."""

import logging
from datetime import date

from ..dominio.errores import PedidoNoEncontradoError
from ..dominio.modelos import EstadoPedido, Pedido
from ..dominio.politicas import puede_devolverse
from .metricas import reembolsos, tracer
from .puertos import RepositorioPedidos

log = logging.getLogger(__name__)


class ServicioPedidos:
    def __init__(self, repo: RepositorioPedidos) -> None:
        self.repo = repo
        self.reembolsos: list[tuple[str, str]] = []  # (pedido, motivo) aprobados

    def buscar(self, pedido_id: str) -> Pedido:
        # Span propio: aparece dentro del span execute_tool que crea el framework.
        with tracer.start_as_current_span("repositorio.obtener") as span:
            span.set_attribute("pedido.id", pedido_id.strip().upper())
            pedido = self.repo.obtener(pedido_id.strip().upper())
            span.set_attribute("pedido.encontrado", pedido is not None)
        if pedido is None:
            log.info("Pedido no encontrado: %s", pedido_id)
            raise PedidoNoEncontradoError(pedido_id)
        return pedido

    def de_cliente(self, correo: str) -> list[Pedido]:
        pedidos = [p for p in self.repo.listar() if p.cliente == correo.strip().lower()]
        return sorted(pedidos, key=lambda p: p.fecha, reverse=True)

    def puede_devolverse(self, pedido: Pedido, hoy: date | None = None) -> bool:
        return puede_devolverse(pedido, hoy or date.today())

    def solicitar_reembolso(self, pedido_id: str, motivo: str, hoy: date | None = None) -> str:
        pedido = self.buscar(pedido_id)
        if not self.puede_devolverse(pedido, hoy):
            return f"El pedido {pedido.id} no cumple la política de devolución (30 días)."
        self.reembolsos.append((pedido.id, motivo))
        reembolsos.add(pedido.total)
        log.info("Reembolso registrado", extra={"pedido": pedido.id})
        return f"Reembolso de {pedido.total:.2f} USD registrado para {pedido.id}."

    def resumen(self) -> dict[str, int]:
        conteo = {estado.value: 0 for estado in EstadoPedido}
        for pedido in self.repo.listar():
            conteo[pedido.estado.value] += 1
        return conteo
