"""Composición: el único lugar donde se eligen los adaptadores concretos."""

from dataclasses import dataclass
from pathlib import Path

from agent_framework import Agent, FileHistoryProvider, SupportsChatGetResponse

from .adaptadores.conocimiento_local import ConocimientoEnArchivos
from .adaptadores.moderador_reglas import ModeradorPorReglas
from .adaptadores.repositorio_json import RepositorioJson
from .aplicacion.agente import crear_agente
from .aplicacion.auditoria import RegistroAuditoria
from .aplicacion.guardrails import ModeradoresEnCadena, crear_guardia
from .aplicacion.herramientas import crear_herramientas
from .aplicacion.memoria import PerfilClienteProvider
from .aplicacion.rag import PoliticasProvider
from .aplicacion.servicio_pedidos import ServicioPedidos
from .config import Config


@dataclass
class Contenedor:
    pedidos: ServicioPedidos
    agente: Agent
    auditoria: RegistroAuditoria


def crear_moderador(config: Config) -> ModeradoresEnCadena:
    """Reglas locales siempre; Azure AI Content Safety y Prompt Shields si están configurados."""
    moderadores = [ModeradorPorReglas()]
    if config.content_safety_endpoint and config.content_safety_key:
        from .adaptadores.content_safety import ModeradorContentSafety
        from .adaptadores.prompt_shields import ModeradorPromptShields

        endpoint, key = config.content_safety_endpoint, config.content_safety_key
        moderadores += [
            ModeradorContentSafety(endpoint, key),
            ModeradorPromptShields(endpoint, key),
        ]
    return ModeradoresEnCadena(*moderadores)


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
    auditoria = RegistroAuditoria()
    middleware = [crear_guardia(crear_moderador(config)), auditoria.middleware()]
    herramientas = crear_herramientas(pedidos)
    agente = crear_agente(client, config.nombre_tienda, herramientas, proveedores, middleware)
    return Contenedor(pedidos=pedidos, agente=agente, auditoria=auditoria)
