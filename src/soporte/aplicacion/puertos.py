"""Puertos: lo que la aplicación necesita del exterior, como interfaces.

El puerto del modelo de lenguaje ya no es nuestro: Agent Framework lo define como
`SupportsChatGetResponse`, y FoundryChatClient (o un cliente simulado) lo implementa.
"""

from collections.abc import Awaitable, Callable
from typing import Protocol

from ..dominio.modelos import Pedido


class RepositorioPedidos(Protocol):
    def obtener(self, pedido_id: str) -> Pedido | None: ...
    def listar(self) -> list[Pedido]: ...


Notificador = Callable[[Pedido], Awaitable[str]]
