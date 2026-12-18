"""Entrada HTTP: el mismo agente, ahora como API con FastAPI."""

from typing import Any

from agent_framework import Agent, AgentResponse, AgentSession, Message
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

SESSION_ID = r"^[a-zA-Z0-9_-]{1,64}$"


class PeticionChat(BaseModel):
    mensaje: str = Field(min_length=1, max_length=2000)
    session_id: str = Field(default="anonimo", pattern=SESSION_ID)


class Aprobacion(BaseModel):
    aprobado: bool


class RespuestaChat(BaseModel):
    respuesta: str
    session_id: str
    # Si el agente pidió una acción sensible, queda en pausa hasta que alguien decida.
    pendiente: dict[str, Any] | None = None


class Conversacion:
    def __init__(self, session: AgentSession) -> None:
        self.session = session
        self.en_pausa: AgentResponse | None = None


def crear_app(agente: Agent) -> FastAPI:
    app = FastAPI(title="Soporte de Tienda Pixel")
    # En memoria: en producción usa un almacén compartido (Redis, Cosmos DB…).
    conversaciones: dict[str, Conversacion] = {}

    def conversacion(session_id: str) -> Conversacion:
        if session_id not in conversaciones:
            conversaciones[session_id] = Conversacion(agente.create_session(session_id=session_id))
        return conversaciones[session_id]

    def responder(session_id: str, resultado: AgentResponse, conv: Conversacion) -> RespuestaChat:
        pendiente = None
        if resultado.user_input_requests:
            conv.en_pausa = resultado
            llamada = resultado.user_input_requests[0].function_call
            pendiente = {"tool": llamada.name, "argumentos": llamada.parse_arguments()}
        return RespuestaChat(respuesta=resultado.text, session_id=session_id, pendiente=pendiente)

    @app.get("/salud")
    async def salud() -> dict[str, str]:
        return {"estado": "ok"}

    @app.post("/chat")
    async def chat(peticion: PeticionChat) -> RespuestaChat:
        conv = conversacion(peticion.session_id)
        if conv.en_pausa:
            raise HTTPException(409, "Hay una acción esperando aprobación en esta sesión")
        resultado = await agente.run(peticion.mensaje, session=conv.session)
        return responder(peticion.session_id, resultado, conv)

    @app.post("/chat/{session_id}/aprobacion")
    async def aprobar(session_id: str, decision: Aprobacion) -> RespuestaChat:
        conv = conversaciones.get(session_id)
        if conv is None or conv.en_pausa is None:
            raise HTTPException(404, "No hay nada pendiente de aprobación")
        respuestas = [
            s.to_function_approval_response(approved=decision.aprobado)
            for s in conv.en_pausa.user_input_requests
        ]
        conv.en_pausa = None
        resultado = await agente.run(
            Message(role="user", contents=respuestas), session=conv.session
        )
        return responder(session_id, resultado, conv)

    return app
