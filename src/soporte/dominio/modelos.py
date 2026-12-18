"""Modelos del negocio: tipos, enums y validación con Pydantic."""

from datetime import date
from enum import StrEnum

from pydantic import BaseModel, Field, computed_field


class EstadoPedido(StrEnum):
    PENDIENTE = "pendiente"
    ENVIADO = "enviado"
    ENTREGADO = "entregado"
    CANCELADO = "cancelado"


class Linea(BaseModel):
    producto: str = Field(min_length=1)
    cantidad: int = Field(gt=0)
    precio: float = Field(ge=0)


class Pedido(BaseModel):
    id: str = Field(pattern=r"^A\d{4}$")
    cliente: str = Field(pattern=r"^[^@\s]+@[^@\s]+$")
    fecha: date
    estado: EstadoPedido = EstadoPedido.PENDIENTE
    lineas: list[Linea] = Field(min_length=1)

    @computed_field
    @property
    def total(self) -> float:
        return round(sum(linea.cantidad * linea.precio for linea in self.lineas), 2)
