"""Composición: el único lugar donde se eligen los adaptadores concretos."""

from dataclasses import dataclass
from pathlib import Path

from .adaptadores.modelo_simulado import ModeloSimulado
from .adaptadores.repositorio_json import RepositorioJson
from .aplicacion.puertos import ModeloDeLenguaje
from .aplicacion.responder_consulta import ResponderConsulta
from .aplicacion.servicio_pedidos import ServicioPedidos


@dataclass
class Contenedor:
    pedidos: ServicioPedidos
    consultas: ResponderConsulta


def construir(datos: Path, modelo: ModeloDeLenguaje | None = None) -> Contenedor:
    pedidos = ServicioPedidos(RepositorioJson(datos))
    return Contenedor(
        pedidos=pedidos, consultas=ResponderConsulta(pedidos, modelo or ModeloSimulado())
    )
