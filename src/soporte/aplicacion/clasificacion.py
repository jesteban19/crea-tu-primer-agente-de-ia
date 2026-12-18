"""Salidas estructuradas: el agente devuelve JSON validado con Pydantic."""

from typing import Literal

from agent_framework import Agent
from pydantic import BaseModel, Field, ValidationError


class Clasificacion(BaseModel):
    categoria: Literal["pedido", "devolucion", "garantia", "pago", "otro"]
    urgencia: int = Field(ge=1, le=5)
    resumen: str = Field(max_length=200)


class SalidaInvalidaError(RuntimeError):
    pass


async def clasificar(agente: Agent, consulta: str, intentos: int = 2) -> Clasificacion:
    """Pide la clasificación y, si el JSON no es válido, reintenta mostrando el error."""
    campos = "categoria (pedido|devolucion|garantia|pago|otro), urgencia (1-5), resumen"
    pedido = f"Clasifica esta consulta. Responde SOLO con JSON con {campos}: {consulta}"
    for _ in range(intentos):
        texto = (await agente.run(pedido)).text.strip().removeprefix("```json").removesuffix("```")
        try:
            return Clasificacion.model_validate_json(texto)
        except ValidationError as e:
            pedido = f"Tu JSON no cumple el esquema ({e.error_count()} errores): {e}. Corrígelo."
    raise SalidaInvalidaError("El agente no produjo una clasificación válida")
