"""Adaptador: pedidos guardados en un archivo JSON."""

import json
from pathlib import Path

from ..dominio.modelos import Pedido


class RepositorioJson:
    def __init__(self, ruta: Path) -> None:
        self.ruta = ruta

    def listar(self) -> list[Pedido]:
        datos = json.loads(self.ruta.read_text(encoding="utf-8"))
        return [Pedido.model_validate(d) for d in datos]

    def obtener(self, pedido_id: str) -> Pedido | None:
        return next((p for p in self.listar() if p.id == pedido_id), None)
