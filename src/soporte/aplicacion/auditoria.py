"""Function middleware: deja constancia de cada tool que ejecuta el agente."""

import logging
from dataclasses import dataclass, field
from typing import Any

from agent_framework import FunctionInvocationContext, function_middleware

from .metricas import tools_ejecutadas

log = logging.getLogger(__name__)


@dataclass
class RegistroAuditoria:
    entradas: list[dict[str, Any]] = field(default_factory=list)

    def middleware(self):
        @function_middleware
        async def auditar(context: FunctionInvocationContext, call_next) -> None:
            argumentos = dict(context.arguments)
            await call_next()  # se ejecuta solo si la tool fue aprobada (o no requería)
            entrada = {"tool": context.function.name, "argumentos": argumentos}
            self.entradas.append(entrada)
            tools_ejecutadas.add(1, {"tool": context.function.name})
            log.info("Tool ejecutada", extra={"tool": context.function.name})

        return auditar
