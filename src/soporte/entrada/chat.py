"""Chat en la terminal: streaming, memoria de la conversación y aprobación humana."""

import re
from collections.abc import Callable
from typing import Any

from agent_framework import Agent

from ..aplicacion.aprobaciones import resolver_aprobaciones

Leer = Callable[[str], str]


def preguntar_aprobacion(leer: Leer) -> Callable[[str, dict[str, Any]], bool]:
    def decidir(nombre: str, argumentos: dict[str, Any]) -> bool:
        return leer(f"¿Aprobar {nombre}({argumentos})? [s/N] ").strip().lower() == "s"

    return decidir


async def conversar(
    agente: Agent, leer: Leer = input, escribir=print, tools=None, cliente: str | None = None
) -> None:
    # Mismo session_id = misma conversación, aunque el programa se haya reiniciado.
    session_id = f"cliente-{re.sub(r'[^a-z0-9]+', '-', cliente.lower())}" if cliente else None
    session = agente.create_session(session_id=session_id)
    escribir("Asistente listo. Escribe 'salir' para terminar.")
    while (pregunta := leer("Tú: ").strip()).lower() not in {"salir", "exit"}:
        if not pregunta:
            continue
        escribir("Soporte: ", end="", flush=True)
        stream = agente.run(pregunta, stream=True, session=session, tools=tools)
        async for actualizacion in stream:
            if actualizacion.text:
                escribir(actualizacion.text, end="", flush=True)
        escribir()
        # Si el modelo pidió una tool que requiere aprobación, la respuesta quedó en pausa.
        final = await stream.get_final_response()
        if final.user_input_requests:
            final = await resolver_aprobaciones(agente, final, session, preguntar_aprobacion(leer))
            escribir(f"Soporte: {final.text}")
