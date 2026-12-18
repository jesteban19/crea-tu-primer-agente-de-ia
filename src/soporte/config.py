"""Configuración leída de variables de entorno (y del archivo .env)."""

import os

from dotenv import load_dotenv


def nombre_tienda() -> str:
    load_dotenv()  # carga .env si existe; no pisa variables ya definidas
    return os.environ.get("TIENDA_NOMBRE", "Tienda Pixel")
