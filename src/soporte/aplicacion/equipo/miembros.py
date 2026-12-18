"""Los miembros del equipo. Una fábrica de clientes permite usar uno simulado en los tests."""

from collections.abc import Callable, Sequence
from typing import Any

from agent_framework import Agent, SupportsChatGetResponse

FabricaCliente = Callable[[str], SupportsChatGetResponse]

ROLES = {
    "triaje": "Clasificas la consulta y la derivas al especialista correcto. No la respondes tú.",
    "pedidos": "Resuelves dudas sobre el estado y el contenido de los pedidos.",
    "devoluciones": "Resuelves devoluciones y reembolsos según la política de 30 días.",
    "redactor": "Escribes un correo de respuesta al cliente, claro y de máximo 120 palabras.",
    "revisor": "Revisas el tono del correo: amable, sin promesas que no podamos cumplir.",
    "logistica": "Analizas el reclamo desde el envío y el almacén.",
    "finanzas": "Analizas el impacto económico del reclamo (reembolsos, costos).",
    "legal": "Analizas si el reclamo implica derechos del consumidor o riesgos legales.",
    "defensor": "Defiendes al cliente en el comité de reembolsos.",
    "auditor": "Cuidas que la decisión cumpla la política y sea justa para la tienda.",
}


def crear_miembro(
    nombre: str,
    fabrica: FabricaCliente,
    herramientas: Sequence[Any] = (),
    handoff: bool = False,
) -> Agent:
    return Agent(
        client=fabrica(nombre),
        name=nombre,
        description=ROLES[nombre],
        instructions=f"Eres '{nombre}' en el equipo de soporte de Tienda Pixel. {ROLES[nombre]}",
        tools=list(herramientas),
        # Handoff exige que cada agente mantenga su historial local sincronizado.
        require_per_service_call_history_persistence=handoff,
    )
