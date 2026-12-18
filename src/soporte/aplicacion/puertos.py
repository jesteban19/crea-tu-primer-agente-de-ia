"""Puertos: lo que la aplicación necesita del exterior, como interfaces."""

from collections.abc import Awaitable, Callable
from typing import Protocol

from ..dominio.modelos import Pedido


class RepositorioPedidos(Protocol):
    def obtener(self, pedido_id: str) -> Pedido | None: ...
    def listar(self) -> list[Pedido]: ...


class ModeloDeLenguaje(Protocol):
    async def completar(self, instrucciones: str, mensaje: str) -> str: ...


Notificador = Callable[[Pedido], Awaitable[str]]
