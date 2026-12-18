"""Concurrente: tres expertos analizan el mismo reclamo a la vez."""

from agent_framework import Workflow
from agent_framework.orchestrations import ConcurrentBuilder

from .miembros import FabricaCliente, crear_miembro

EXPERTOS = ("logistica", "finanzas", "legal")


def crear_analisis(fabrica: FabricaCliente) -> Workflow:
    return ConcurrentBuilder(participants=[crear_miembro(n, fabrica) for n in EXPERTOS]).build()


async def analizar_reclamo(workflow: Workflow, reclamo: str) -> dict[str, str]:
    resultado = await workflow.run(reclamo)
    respuesta = resultado.get_outputs()[-1]
    return {m.author_name: m.text for m in respuesta.messages if m.role == "assistant"}
