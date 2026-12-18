"""Adaptador: repositorio en memoria, ideal para tests."""

from ..dominio.modelos import Pedido


class RepositorioEnMemoria:
    def __init__(self, pedidos: list[Pedido]) -> None:
        self._pedidos = {p.id: p for p in pedidos}

    def obtener(self, pedido_id: str) -> Pedido | None:
        return self._pedidos.get(pedido_id)

    def listar(self) -> list[Pedido]:
        return list(self._pedidos.values())
