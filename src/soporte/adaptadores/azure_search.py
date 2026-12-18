"""Adaptador: RAG con Azure AI Search (búsqueda semántica en la nube).

Requiere: uv sync --group azure-search  (el paquete está en preview).
"""

import os

from azure.identity import AzureCliCredential


def crear_provider_azure_search():
    from agent_framework.azure import AzureAISearchContextProvider

    return AzureAISearchContextProvider(
        endpoint=os.environ["AZURE_SEARCH_ENDPOINT"],
        index_name=os.environ["AZURE_SEARCH_INDEX"],
        credential=AzureCliCredential(),
        mode="semantic",
        top_k=3,
    )
