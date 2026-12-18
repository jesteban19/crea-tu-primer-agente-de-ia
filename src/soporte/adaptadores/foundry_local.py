"""Adaptador: modelos que corren en tu máquina con Foundry Local.

Instala el runtime (https://learn.microsoft.com/azure/foundry-local/get-started):
    Windows: winget install Microsoft.FoundryLocal
    macOS:   brew tap microsoft/foundrylocal && brew install foundrylocal
y el SDK de Python: uv sync --group local
"""

from contextlib import contextmanager
from typing import Any

APP = "soporte-tienda"


def _manager():
    from foundry_local_sdk import Configuration, FoundryLocalManager

    if FoundryLocalManager.instance is None:
        FoundryLocalManager.initialize(Configuration(app_name=APP))
    return FoundryLocalManager.instance


def config_juez_chat(alias: str = "qwen2.5-0.5b") -> Any:
    """Configuración OpenAI-compatible para azure-ai-evaluation con un modelo local."""
    from azure.ai.evaluation import OpenAIModelConfiguration

    manager = _manager()
    modelo = manager.catalog.get_model(alias)
    modelo.download()  # solo la primera vez; después usa la caché local
    modelo.load()
    manager.start_web_service()
    return OpenAIModelConfiguration(
        type="openai", api_key="none", model=modelo.id, base_url=f"{manager.urls[0]}/v1"
    )


@contextmanager
def sesion_de_decision(alias: str):
    """Abre un DecisionSession con un modelo de decisión registrado en el catálogo local.

    TODO: verificar. La Decision API (`/v1/systemone`) está en preview y aún no tiene
    documentación en Microsoft Learn; los modelos de decisión no están en el catálogo
    público y deben registrarse en el catálogo local.
    """
    from foundry_local_sdk import CatalogType, DecisionSession

    modelo = _manager().get_catalog(CatalogType.LOCAL).get_model(alias)
    modelo.load()
    with DecisionSession(modelo) as sesion:
        yield sesion
