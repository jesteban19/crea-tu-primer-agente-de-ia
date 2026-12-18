"""Logging configurado una sola vez, en el punto de entrada. Texto o JSON con trace_id."""

import json
import logging
from datetime import UTC, datetime

from opentelemetry import trace

FORMATO = "%(asctime)s %(levelname)s %(name)s: %(message)s"


class FormatoJson(logging.Formatter):
    CAMPOS_EXTRA = ("pedido", "tool", "cliente")

    def format(self, record: logging.LogRecord) -> str:
        datos = {
            "ts": datetime.fromtimestamp(record.created, UTC).isoformat(),
            "nivel": record.levelname,
            "logger": record.name,
            "mensaje": record.getMessage(),
        }
        contexto = trace.get_current_span().get_span_context()
        if contexto.is_valid:
            # Con estos ids saltas del log a la traza completa en Application Insights.
            datos["trace_id"] = format(contexto.trace_id, "032x")
            datos["span_id"] = format(contexto.span_id, "016x")
        for campo in self.CAMPOS_EXTRA:
            if hasattr(record, campo):
                datos[campo] = getattr(record, campo)
        if record.exc_info:
            datos["error"] = self.formatException(record.exc_info)
        return json.dumps(datos, ensure_ascii=False)


def configurar_logging(nivel: str = "INFO", en_json: bool = False) -> None:
    handler = logging.StreamHandler()
    handler.setFormatter(FormatoJson() if en_json else logging.Formatter(FORMATO))
    logging.basicConfig(level=nivel, handlers=[handler], force=True)
