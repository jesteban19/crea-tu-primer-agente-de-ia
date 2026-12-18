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
    foundry_project_endpoint: str = ""
    foundry_model: str = ""
    content_safety_endpoint: str = ""
    content_safety_key: str | None = field(default=None, repr=False)
    log_json: bool = False
    appinsights: str | None = field(default=None, repr=False)
    otlp_endpoint: str = ""


def cargar_config(usar_dotenv: bool = True) -> Config:
    if usar_dotenv:
        load_dotenv()
    return Config(
        nombre_tienda=os.environ.get("TIENDA_NOMBRE", "Tienda Pixel"),
        log_level=os.environ.get("SOPORTE_LOG_LEVEL", "INFO").upper(),
        avisos_token=os.environ.get("AVISOS_WEBHOOK_TOKEN") or None,
        foundry_project_endpoint=os.environ.get("FOUNDRY_PROJECT_ENDPOINT", "").strip(),
        foundry_model=os.environ.get("FOUNDRY_MODEL", "").strip(),
        content_safety_endpoint=os.environ.get("CONTENT_SAFETY_ENDPOINT", "").strip(),
        content_safety_key=os.environ.get("CONTENT_SAFETY_KEY") or None,
        log_json=os.environ.get("SOPORTE_LOG_JSON", "false").lower() in {"1", "true", "si"},
        appinsights=os.environ.get("APPLICATIONINSIGHTS_CONNECTION_STRING") or None,
        otlp_endpoint=os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT", "").strip(),
    )


def exigir(valor: str | None, nombre: str) -> str:
    """Falla temprano y con un mensaje claro si falta un secreto obligatorio."""
    if not valor:
        raise ConfigError(f"Falta {nombre}. Copia .env.example a .env y complétalo.")
    return valor


def validar_foundry(config: Config) -> tuple[str, str]:
    """Devuelve (endpoint, modelo) o explica qué falta."""
    endpoint = exigir(config.foundry_project_endpoint, "FOUNDRY_PROJECT_ENDPOINT")
    modelo = exigir(config.foundry_model, "FOUNDRY_MODEL")
    if not endpoint.startswith("https://") or "/api/projects/" not in endpoint:
        raise ConfigError(
            "FOUNDRY_PROJECT_ENDPOINT debe ser el endpoint del proyecto (…/api/projects/…)"
        )
    return endpoint, modelo


def enmascarar(secreto: str) -> str:
    return "****" + secreto[-4:] if len(secreto) > 4 else "****"
