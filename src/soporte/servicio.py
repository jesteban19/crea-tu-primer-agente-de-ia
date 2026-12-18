"""Casos de uso del soporte: funciones y clases con type hints."""

from datetime import date, timedelta

from .errores import PedidoNoEncontrado
from .modelos import EstadoPedido, Pedido
from .repositorio import RepositorioPedidos

DIAS_PARA_DEVOLVER = 30


class ServicioPedidos:
    def __init__(self, repo: RepositorioPedidos) -> None:
        self.repo = repo

    def buscar(self, pedido_id: str) -> Pedido:
        pedido = self.repo.obtener(pedido_id.strip().upper())
        if pedido is None:
            raise PedidoNoEncontrado(pedido_id)
        return pedido

    def de_cliente(self, correo: str) -> list[Pedido]:
        pedidos = [p for p in self.repo.listar() if p.cliente == correo.strip().lower()]
        return sorted(pedidos, key=lambda p: p.fecha, reverse=True)

    def puede_devolverse(self, pedido: Pedido, hoy: date | None = None) -> bool:
        hoy = hoy or date.today()
        entregado = pedido.estado is EstadoPedido.ENTREGADO
        return entregado and hoy - pedido.fecha <= timedelta(days=DIAS_PARA_DEVOLVER)

    def resumen(self) -> dict[str, int]:
        conteo = {estado.value: 0 for estado in EstadoPedido}
        for pedido in self.repo.listar():
            conteo[pedido.estado.value] += 1
        return conteo
