"""Cliente de chat simulado para tests: responde según reglas, sin red ni costo.

Cumple el mismo contrato que FoundryChatClient u OpenAIChatClient, así que el Agent
no nota la diferencia: invoca tools, guarda historial, hace streaming y emite trazas.
"""

from collections.abc import Callable, Sequence
from typing import Any

from agent_framework import (
    BaseChatClient,
    ChatMiddlewareLayer,
    ChatResponse,
    ChatResponseUpdate,
    Content,
    FunctionInvocationLayer,
    Message,
)
from agent_framework.observability import ChatTelemetryLayer

Responder = Callable[[Sequence[Message]], Message]


def texto(t: str) -> Message:
    """Respuesta de texto del asistente."""
    return Message(role="assistant", contents=[t])


def llamar(tool: str, /, **argumentos: Any) -> Message:
    """Respuesta en la que el modelo pide ejecutar una tool (con estos argumentos)."""
    return Message(
        role="assistant",
        contents=[Content.from_function_call(call_id="call-1", name=tool, arguments=argumentos)],
    )


def resultado_de_tool(mensajes: Sequence[Message]) -> Any | None:
    """Si el último mensaje trae el resultado de una tool, lo devuelve."""
    for c in mensajes[-1].contents:
        if c.type == "function_result":
            return c.result
    return None


class ScriptedChatClient(
    FunctionInvocationLayer, ChatMiddlewareLayer, ChatTelemetryLayer, BaseChatClient
):
    OTEL_PROVIDER_NAME = "scripted"

    def __init__(self, responder: Responder | str, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.responder: Responder = (
            (lambda _m: texto(responder)) if isinstance(responder, str) else responder
        )
        self.peticiones: list[list[Message]] = []
        self.opciones: list[dict[str, Any]] = []

    def _inner_get_response(self, *, messages, stream, options, **kwargs):
        self.peticiones.append(list(messages))
        self.opciones.append(dict(options or {}))
        respuesta = self.responder(messages)
        if stream:
            return self._build_response_stream(self._trozos(respuesta))
        return self._completa(respuesta, len(messages))

    async def _completa(self, respuesta: Message, n_mensajes: int) -> ChatResponse:
        uso = {"input_token_count": 10 * n_mensajes, "output_token_count": 5}
        return ChatResponse(messages=[respuesta], usage_details=uso)

    async def _trozos(self, respuesta: Message):
        # Entrega el texto palabra por palabra, como un modelo real en streaming.
        for c in respuesta.contents:
            if c.type == "text":
                palabras = (c.text or "").split(" ")
                for i, palabra in enumerate(palabras):
                    fin = "" if i == len(palabras) - 1 else " "
                    yield ChatResponseUpdate(
                        role="assistant", contents=[Content.from_text(palabra + fin)]
                    )
            else:
                yield ChatResponseUpdate(role="assistant", contents=[c])
