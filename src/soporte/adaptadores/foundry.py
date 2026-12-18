"""Adaptador: el modelo desplegado en tu proyecto de Azure AI Foundry."""

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

from ..config import Config, validar_foundry


def crear_cliente_foundry(config: Config) -> FoundryChatClient:
    endpoint, modelo = validar_foundry(config)
    # AzureCliCredential reutiliza tu `az login`: no hay claves en el código.
    return FoundryChatClient(
        project_endpoint=endpoint, model=modelo, credential=AzureCliCredential()
    )
