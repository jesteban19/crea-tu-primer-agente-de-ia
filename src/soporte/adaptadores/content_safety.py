"""Adaptador de Azure AI Content Safety: odio, autolesión, contenido sexual y violencia."""

from azure.ai.contentsafety.aio import ContentSafetyClient
from azure.ai.contentsafety.models import AnalyzeTextOptions
from azure.core.credentials import AzureKeyCredential

from ..dominio.moderacion import Veredicto


class ModeradorContentSafety:
    def __init__(self, endpoint: str, key: str, umbral: int = 2) -> None:
        # Severidad 0 (segura), 2 (baja), 4 (media), 6 (alta). Bloquea desde el umbral.
        self.client = ContentSafetyClient(endpoint, AzureKeyCredential(key))
        self.umbral = umbral

    async def revisar(self, texto: str) -> Veredicto:
        resultado = await self.client.analyze_text(AnalyzeTextOptions(text=texto[:10_000]))
        motivos = [
            f"{c.category}:{c.severity}"
            for c in resultado.categories_analysis
            if c.severity is not None and c.severity >= self.umbral
        ]
        return Veredicto(permitido=not motivos, motivos=motivos)
