"""Composición: el único lugar donde se eligen los adaptadores concretos."""

from dataclasses import dataclass
from pathlib import Path

from agent_framework import Agent, FileHistoryProvider, SupportsChatGetResponse

from .adaptadores.conocimiento_local import ConocimientoEnArchivos
from .adaptadores.repositorio_json import RepositorioJson
from .aplicacion.agente import crear_agente
from .aplicacion.herramientas import crear_herramientas
from .aplicacion.memoria import PerfilClienteProvider
from .aplicacion.rag import PoliticasProvider
from .aplicacion.servicio_pedidos import ServicioPedidos
from .config import Config


@dataclass
class Contenedor:
    pedidos: ServicioPedidos
    agente: Agent


def construir(
    datos: Path,
    config: Config,
    client: SupportsChatGetResponse | None = None,
    conocimiento: Path = Path("conocimiento"),
    memoria: Path = Path(".memoria"),
) -> Contenedor:
    if client is None:
        # Import diferido: los tests pasan un cliente simulado y nunca tocan Azure.
        from .adaptadores.foundry import crear_cliente_foundry

        client = crear_cliente_foundry(config)
    pedidos = ServicioPedidos(RepositorioJson(datos))
    proveedores = [
        FileHistoryProvider(memoria),  # cada conversación en un archivo, por session_id
        PerfilClienteProvider(),
        PoliticasProvider(ConocimientoEnArchivos(conocimiento)),
    ]
    agente = crear_agente(client, config.nombre_tienda, crear_herramientas(pedidos), proveedores)
    return Contenedor(pedidos=pedidos, agente=agente)
