"""RAG: antes de cada respuesta, busca las políticas relevantes y se las da al modelo."""

from typing import Any

from agent_framework import ContextProvider, Message

from .puertos import BaseConocimiento


class PoliticasProvider(ContextProvider):
    def __init__(self, conocimiento: BaseConocimiento, top_k: int = 2) -> None:
        super().__init__("politicas")
        self.conocimiento = conocimiento
        self.top_k = top_k

    async def before_run(self, *, agent, session, context, state: dict[str, Any]) -> None:
        pregunta = " ".join(m.text or "" for m in context.input_messages)
        encontrados = self.conocimiento.buscar(pregunta, self.top_k)
        if not encontrados:
            return  # sin documentos relevantes: el agente usa sus tools o dice que no sabe
        politicas = "\n\n".join(f"[{f.fuente}] {f.texto}" for f in encontrados)
        context.extend_messages(
            self.source_id,
            [Message(role="user", contents=[f"Políticas de la tienda:\n{politicas}"])],
        )
        context.extend_instructions(
            self.source_id,
            "Si usas una política, cita su archivo entre corchetes, por ejemplo [envios.md].",
        )
