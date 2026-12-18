"""Prompt Shields: detecta jailbreaks del usuario e inyecciones escondidas en documentos."""

import httpx

from ..dominio.moderacion import Veredicto

API_VERSION = "2024-09-01"


class ModeradorPromptShields:
    def __init__(self, endpoint: str, key: str, client: httpx.AsyncClient | None = None) -> None:
        self.url = f"{endpoint.rstrip('/')}/contentsafety/text:shieldPrompt"
        self.key = key
        self.client = client or httpx.AsyncClient(timeout=10)

    async def analizar(self, prompt: str, documentos: list[str] | None = None) -> Veredicto:
        # Solo se envía el mensaje del usuario y los documentos; nunca las instrucciones.
        respuesta = await self.client.post(
            self.url,
            params={"api-version": API_VERSION},
            headers={"Ocp-Apim-Subscription-Key": self.key},
            json={"userPrompt": prompt, "documents": documentos or []},
        )
        respuesta.raise_for_status()
        datos = respuesta.json()
        motivos = []
        if datos.get("userPromptAnalysis", {}).get("attackDetected"):
            motivos.append("jailbreak en el prompt")
        for i, doc in enumerate(datos.get("documentsAnalysis", [])):
            if doc.get("attackDetected"):
                motivos.append(f"inyección en el documento {i}")
        return Veredicto(permitido=not motivos, motivos=motivos)

    async def revisar(self, texto: str) -> Veredicto:
        return await self.analizar(texto)
