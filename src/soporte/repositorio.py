"""Dónde viven los pedidos. El servicio depende del Protocol, no del archivo."""

import json
from pathlib import Path
from typing import Protocol

from .modelos import Pedido


class RepositorioPedidos(Protocol):
    def obtener(self, pedido_id: str) -> Pedido | None: ...
    def listar(self) -> list[Pedido]: ...


class RepositorioEnMemoria:
    def __init__(self, pedidos: list[Pedido]) -> None:
        self._pedidos = {p.id: p for p in pedidos}

    def obtener(self, pedido_id: str) -> Pedido | None:
        return self._pedidos.get(pedido_id)

    def listar(self) -> list[Pedido]:
        return list(self._pedidos.values())


class RepositorioJson:
    def __init__(self, ruta: Path) -> None:
        self.ruta = ruta

    def listar(self) -> list[Pedido]:
        datos = json.loads(self.ruta.read_text(encoding="utf-8"))
        return [Pedido.model_validate(d) for d in datos]

    def obtener(self, pedido_id: str) -> Pedido | None:
        return next((p for p in self.listar() if p.id == pedido_id), None)
