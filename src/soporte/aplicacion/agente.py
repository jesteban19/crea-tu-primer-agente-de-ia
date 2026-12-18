"""El agente de soporte. No sabe qué modelo usa: recibe un chat client."""

from collections.abc import AsyncIterator, Sequence
from typing import Any

from agent_framework import Agent, AgentSession, SupportsChatGetResponse

from .instrucciones import instrucciones_para


def crear_agente(
    client: SupportsChatGetResponse,
    tienda: str = "Tienda Pixel",
    herramientas: Sequence[Any] = (),
    proveedores: Sequence[Any] = (),
    middleware: Sequence[Any] = (),
) -> Agent:
    return Agent(
        client=client,
        name="Soporte",
        instructions=instrucciones_para(tienda),
        tools=list(herramientas),
        context_providers=list(proveedores),  # historial, perfil y políticas (RAG)
        middleware=list(middleware),  # guardrails y auditoría
    )


async def preguntar(agente: Agent, pregunta: str, session: AgentSession | None = None) -> str:
    respuesta = await agente.run(pregunta, session=session)
    return respuesta.text


async def preguntar_en_streaming(
    agente: Agent, pregunta: str, session: AgentSession | None = None
) -> AsyncIterator[str]:
    # stream=True entrega el texto a medida que el modelo lo genera.
    async for actualizacion in agente.run(pregunta, stream=True, session=session):
        if actualizacion.text:
            yield actualizacion.text
