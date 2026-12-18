"""Arranque en producción: configuración, telemetría, composición y servidor HTTP."""

import os
from pathlib import Path

from ..adaptadores.telemetria import configurar_telemetria
from ..config import cargar_config
from ..contenedor import construir
from ..registro import configurar_logging
from .api import crear_app


def crear_app_produccion():
    config = cargar_config()
    configurar_logging(config.log_level, en_json=True)  # en la nube, logs en JSON
    configurar_telemetria(config)
    datos = Path(os.environ.get("SOPORTE_DATOS", "datos/pedidos.json"))
    return crear_app(construir(datos, config).agente)


def main() -> None:
    import uvicorn

    puerto = int(os.environ.get("PORT", "8000"))
    uvicorn.run(crear_app_produccion(), host="0.0.0.0", port=puerto)  # noqa: S104 (contenedor)
