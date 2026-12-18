"""Spans y métricas propias: lo que el framework no sabe de tu negocio."""

from agent_framework.observability import get_meter, get_tracer

tracer = get_tracer("soporte")
meter = get_meter("soporte")

tools_ejecutadas = meter.create_counter(
    "soporte.tools", unit="1", description="Tools ejecutadas por el agente, por nombre"
)
reembolsos = meter.create_counter(
    "soporte.reembolsos.usd", unit="USD", description="Dinero reembolsado"
)
bloqueos = meter.create_counter(
    "soporte.guardrails.bloqueos", unit="1", description="Mensajes bloqueados por guardrails"
)
