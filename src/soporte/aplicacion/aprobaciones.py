"""Human-in-the-loop: una persona decide antes de ejecutar las tools sensibles."""

from collections.abc import Callable
from typing import Any

from agent_framework import Agent, AgentResponse, AgentSession, Message

Decidir = Callable[[str, dict[str, Any]], bool]


async def resolver_aprobaciones(
    agente: Agent, respuesta: AgentResponse, session: AgentSession, decidir: Decidir
) -> AgentResponse:
    while respuesta.user_input_requests:
        decisiones = []
        for solicitud in respuesta.user_input_requests:
            llamada = solicitud.function_call
            aprobado = decidir(llamada.name, llamada.parse_arguments())
            decisiones.append(solicitud.to_function_approval_response(approved=aprobado))
        # La decisión vuelve al agente, en la misma sesión, como mensaje del usuario.
        respuesta = await agente.run(Message(role="user", contents=decisiones), session=session)
    return respuesta
