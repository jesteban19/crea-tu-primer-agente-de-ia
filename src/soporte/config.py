"""Configuración desde variables de entorno. Los secretos nunca van en el código."""

import os
from dataclasses import dataclass, field

from dotenv import load_dotenv


class ConfigError(RuntimeError):
    """Falta configuración obligatoria."""


@dataclass(frozen=True)
class Config:
    nombre_tienda: str = "Tienda Pixel"
    log_level: str = "INFO"
    # repr=False: el token no aparece si alguien imprime la configuración.
    avisos_token: str | None = field(default=None, repr=False)


def cargar_config(usar_dotenv: bool = True) -> Config:
    if usar_dotenv:
        load_dotenv()
    return Config(
        nombre_tienda=os.environ.get("TIENDA_NOMBRE", "Tienda Pixel"),
        log_level=os.environ.get("SOPORTE_LOG_LEVEL", "INFO").upper(),
        avisos_token=os.environ.get("AVISOS_WEBHOOK_TOKEN") or None,
    )


def exigir(valor: str | None, nombre: str) -> str:
    """Falla temprano y con un mensaje claro si falta un secreto obligatorio."""
    if not valor:
        raise ConfigError(f"Falta {nombre}. Copia .env.example a .env y complétalo.")
    return valor


def enmascarar(secreto: str) -> str:
    return "****" + secreto[-4:] if len(secreto) > 4 else "****"
