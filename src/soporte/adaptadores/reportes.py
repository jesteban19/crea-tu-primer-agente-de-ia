"""SOLID: cada exportador hace una sola cosa y se agregan sin tocar los demás."""

import csv
import io
import json
from typing import Protocol

from ..dominio.modelos import Pedido


class Exportador(Protocol):
    extension: str

    def exportar(self, pedidos: list[Pedido]) -> str: ...


class ExportadorJson:
    extension = "json"

    def exportar(self, pedidos: list[Pedido]) -> str:
        return json.dumps([p.model_dump(mode="json") for p in pedidos], ensure_ascii=False)


class ExportadorCsv:
    extension = "csv"

    def exportar(self, pedidos: list[Pedido]) -> str:
        salida = io.StringIO()
        writer = csv.writer(salida)
        writer.writerow(["id", "cliente", "fecha", "estado", "total"])
        for p in pedidos:
            writer.writerow([p.id, p.cliente, p.fecha.isoformat(), p.estado.value, p.total])
        return salida.getvalue()


EXPORTADORES: dict[str, Exportador] = {"json": ExportadorJson(), "csv": ExportadorCsv()}


def generar_reporte(pedidos: list[Pedido], exportador: Exportador) -> str:
    # Depende de la abstracción (Protocol), no de un formato concreto.
    return exportador.exportar(pedidos)
