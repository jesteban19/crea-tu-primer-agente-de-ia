"""Configurar OpenTelemetry una vez, al arrancar. Sin destino configurado, no hace nada."""

from agent_framework.observability import (
    configure_otel_providers,
    create_resource,
    enable_instrumentation,
)

from ..config import Config

SERVICIO = "soporte-tienda"


def configurar_telemetria(config: Config, sensibles: bool = False) -> str:
    """Devuelve el destino elegido: 'azure-monitor', 'otlp' o 'apagada'."""
    if config.appinsights:
        from azure.monitor.opentelemetry import configure_azure_monitor

        # Producción: trazas, métricas y logs a Application Insights.
        configure_azure_monitor(
            connection_string=config.appinsights,
            resource=create_resource(service_name=SERVICIO),
            enable_live_metrics=True,
        )
        # Activa los spans de Agent Framework (invoke_agent, chat, execute_tool).
        enable_instrumentation(enable_sensitive_data=sensibles)
        return "azure-monitor"
    if config.otlp_endpoint:
        # Desarrollo: un colector OTLP local, como el dashboard de Aspire o Jaeger.
        configure_otel_providers(
            service_name=SERVICIO,
            otlp_endpoint=config.otlp_endpoint,
            enable_sensitive_data=sensibles,
        )
        return "otlp"
    return "apagada"
