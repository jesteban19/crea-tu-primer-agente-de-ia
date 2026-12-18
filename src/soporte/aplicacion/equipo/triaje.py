"""Handoff: el agente de triaje deriva la conversación al especialista adecuado."""

from agent_framework import Workflow
from agent_framework.orchestrations import HandoffBuilder

from ..herramientas import crear_herramientas
from ..servicio_pedidos import ServicioPedidos
from .miembros import FabricaCliente, crear_miembro

ESPECIALISTAS = {"pedidos", "devoluciones"}


def crear_mesa_de_ayuda(fabrica: FabricaCliente, servicio: ServicioPedidos) -> Workflow:
    tools = {t.name: t for t in crear_herramientas(servicio)}
    triaje = crear_miembro("triaje", fabrica, handoff=True)
    pedidos = crear_miembro(
        "pedidos", fabrica, [tools["consultar_pedido"], tools["pedidos_del_cliente"]], handoff=True
    )
    devoluciones = crear_miembro(
        "devoluciones",
        fabrica,
        [tools["verificar_devolucion"], tools["solicitar_reembolso"]],
        handoff=True,
    )
    return (
        HandoffBuilder(participants=[triaje, pedidos, devoluciones])
        .with_start_agent(triaje)
        .add_handoff(triaje, [pedidos, devoluciones])
        # Termina cuando responde un especialista (en un chat real seguiría con el cliente).
        .with_termination_condition(
            lambda mensajes: any(m.author_name in ESPECIALISTAS for m in mensajes)
        )
        .build()
    )


async def atender(workflow: Workflow, consulta: str) -> tuple[str, str]:
    """Devuelve (quién respondió, la respuesta)."""
    resultado = await workflow.run(consulta)
    ultima = [r for r in resultado.get_outputs() if r.text][-1]
    autor = next((m.author_name for m in reversed(ultima.messages) if m.author_name), "")
    return autor, ultima.text
