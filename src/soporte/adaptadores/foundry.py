"""Adaptador: el modelo desplegado en tu proyecto de Azure AI Foundry."""

from agent_framework.foundry import FoundryChatClient
from azure.identity import DefaultAzureCredential

from ..config import Config, validar_foundry


def crear_cliente_foundry(config: Config) -> FoundryChatClient:
    endpoint, modelo = validar_foundry(config)
    # DefaultAzureCredential usa tu `az login` en local y la identidad administrada en
    # Azure Container Apps: no hay claves en el código.
    return FoundryChatClient(
        project_endpoint=endpoint, model=modelo, credential=DefaultAzureCredential()
    )
