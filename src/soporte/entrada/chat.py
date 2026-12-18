"""Chat en la terminal: streaming y una sesión con memoria por conversación."""

from collections.abc import Callable

from agent_framework import Agent

from ..aplicacion.agente import preguntar_en_streaming

Leer = Callable[[str], str]


async def conversar(agente: Agent, leer: Leer = input, escribir=print) -> None:
    session = agente.create_session()  # una sesión = una conversación con memoria
    escribir("Asistente listo. Escribe 'salir' para terminar.")
    while (pregunta := leer("Tú: ").strip()).lower() not in {"salir", "exit"}:
        if not pregunta:
            continue
        escribir("Soporte: ", end="", flush=True)
        async for trozo in preguntar_en_streaming(agente, pregunta, session):
            escribir(trozo, end="", flush=True)
        escribir()
