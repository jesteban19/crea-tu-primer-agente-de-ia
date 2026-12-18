"""Guardrails: revisan la entrada antes del modelo y la salida antes del cliente."""

import logging

from agent_framework import AgentContext, AgentResponse, Message, agent_middleware

from ..dominio.moderacion import Veredicto
from .metricas import bloqueos
from .puertos import Moderador

log = logging.getLogger(__name__)

RESPUESTA_BLOQUEO = "Lo siento, no puedo ayudarte con eso. ¿Te ayudo con alguno de tus pedidos?"


class ModeradoresEnCadena:
    """Combina varios moderadores: basta con que uno bloquee."""

    def __init__(self, *moderadores: Moderador) -> None:
        self.moderadores = moderadores

    async def revisar(self, texto: str) -> Veredicto:
        motivos: list[str] = []
        for moderador in self.moderadores:
            motivos.extend((await moderador.revisar(texto)).motivos)
        return Veredicto(permitido=not motivos, motivos=motivos)


def bloquear(context: AgentContext, motivo: str) -> None:
    log.warning("Bloqueado: %s", motivo)
    bloqueos.add(1, {"etapa": motivo.split(":")[0]})
    context.result = AgentResponse(
        messages=[Message(role="assistant", contents=[RESPUESTA_BLOQUEO])]
    )


def crear_guardia(moderador: Moderador):
    @agent_middleware
    async def guardia(context: AgentContext, call_next) -> None:
        entrada = " ".join(m.text or "" for m in context.messages if m.role == "user")
        veredicto = await moderador.revisar(entrada)
        if not veredicto.permitido:
            bloquear(context, f"entrada: {veredicto.motivos}")
            return  # sin call_next: el modelo nunca ve la solicitud

        await call_next()

        if isinstance(context.result, AgentResponse):
            salida = await moderador.revisar(context.result.text)
            if not salida.permitido:
                bloquear(context, f"salida: {salida.motivos}")

    return guardia
