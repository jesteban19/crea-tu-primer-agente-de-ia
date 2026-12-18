"""Context provider propio: recuerda quién es el cliente durante la conversación."""

import re
from typing import Any

from agent_framework import ContextProvider

CORREO = re.compile(r"[^@\s]+@[^@\s]+\.\w+")
NOMBRE = re.compile(r"\bme llamo (\w+)", re.IGNORECASE)


class PerfilClienteProvider(ContextProvider):
    def __init__(self) -> None:
        super().__init__("perfil")

    async def before_run(self, *, agent, session, context, state: dict[str, Any]) -> None:
        perfil = state.get("perfil", {})
        if perfil:
            datos = ", ".join(f"{clave}: {valor}" for clave, valor in perfil.items())
            context.extend_instructions(self.source_id, f"Datos del cliente: {datos}.")

    async def after_run(self, *, agent, session, context, state: dict[str, Any]) -> None:
        texto = " ".join(m.text or "" for m in context.input_messages)
        perfil = state.setdefault("perfil", {})
        if correo := CORREO.search(texto):
            perfil["correo"] = correo.group(0).lower()
        if nombre := NOMBRE.search(texto):
            perfil["nombre"] = nombre.group(1).capitalize()
