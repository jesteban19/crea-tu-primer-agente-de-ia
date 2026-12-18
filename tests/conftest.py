"""Fixtures compartidas por todos los tests."""

from pathlib import Path

import pytest
from agent_framework.observability import enable_instrumentation
from opentelemetry import metrics, trace
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import InMemoryMetricReader
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter

from soporte.adaptadores.repositorio_json import RepositorioJson
from soporte.aplicacion.servicio_pedidos import ServicioPedidos

RAIZ = Path(__file__).parents[1]

# OpenTelemetry en memoria: los tests inspeccionan spans y métricas sin enviar nada.
# Los proveedores globales solo se pueden fijar una vez por proceso.
EXPORTADOR = InMemorySpanExporter()
LECTOR = InMemoryMetricReader()
_proveedor = TracerProvider()
_proveedor.add_span_processor(SimpleSpanProcessor(EXPORTADOR))
trace.set_tracer_provider(_proveedor)
metrics.set_meter_provider(MeterProvider(metric_readers=[LECTOR]))
enable_instrumentation(enable_sensitive_data=False)


@pytest.fixture
def spans():
    EXPORTADOR.clear()
    yield EXPORTADOR
    EXPORTADOR.clear()


@pytest.fixture
def metrica():
    """Devuelve una función que suma los puntos de una métrica por nombre."""

    def valor(nombre: str, **atributos) -> float:
        total = 0.0
        datos = LECTOR.get_metrics_data()  # None si aún no hubo mediciones
        for recurso in datos.resource_metrics if datos else []:
            for alcance in recurso.scope_metrics:
                for m in alcance.metrics:
                    if m.name == nombre:
                        total += sum(
                            p.value
                            for p in m.data.data_points
                            if atributos.items() <= dict(p.attributes).items()
                        )
        return total

    return valor


@pytest.fixture
def datos() -> Path:
    return RAIZ / "datos" / "pedidos.json"


@pytest.fixture
def servicio(datos) -> ServicioPedidos:
    return ServicioPedidos(RepositorioJson(datos))
