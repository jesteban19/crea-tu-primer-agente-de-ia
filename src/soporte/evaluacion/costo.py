"""Costo por respuesta a partir de los tokens que reporta el modelo."""

from dataclasses import dataclass

from agent_framework import AgentResponse


@dataclass(frozen=True)
class Tarifa:
    """USD por millón de tokens. Revisa los precios vigentes de tu modelo en Azure."""

    entrada: float
    salida: float


TARIFA_EJEMPLO = Tarifa(entrada=0.15, salida=0.60)


def tokens(respuesta: AgentResponse) -> tuple[int, int]:
    uso = respuesta.usage_details or {}
    return int(uso.get("input_token_count") or 0), int(uso.get("output_token_count") or 0)


def costo_usd(respuesta: AgentResponse, tarifa: Tarifa = TARIFA_EJEMPLO) -> float:
    entrada, salida = tokens(respuesta)
    return (entrada * tarifa.entrada + salida * tarifa.salida) / 1_000_000
