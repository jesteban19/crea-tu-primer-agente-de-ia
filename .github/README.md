# Módulo 08 · Muralla de Guardrails

[← 07 · Consejo Multiagente](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/07-multiagente) · [Todos los módulos](https://github.com/jesteban19/crea-tu-primer-agente-de-ia#-el-mapa-12-módulos-12-ramas) · [09 · Torre de Observabilidad →](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/09-observabilidad)

Protege tu agente con Azure AI Content Safety, Prompt Shields, middleware de agentes, validación de salidas y human-in-the-loop.

> Esta rama es el proyecto `soporte-tienda` **tal como queda al terminar el módulo 08**.
> ¿Vas a empezar este módulo? Parte de la rama [`07-multiagente`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/07-multiagente).

### [▶ Seguir este módulo en la plataforma](https://workshop-agent.cajaturbo.com/region/08-muralla-de-guardrails)

## Qué construyes

Moderación en cadena, Content Safety, Prompt Shields, auditoría y salidas validadas.

| Lección | Qué haces | Min |
| --- | --- | ---: |
| [Azure AI Content Safety](https://workshop-agent.cajaturbo.com/region/08-muralla-de-guardrails/01-azure-ai-content-safety) | Define el puerto Moderador, una primera barrera local con reglas y el adaptador de Azure AI Content Safety. | 30 |
| [Prompt Shields](https://workshop-agent.cajaturbo.com/region/08-muralla-de-guardrails/02-prompt-shields) | Detecta intentos de jailbreak y prompts inyectados en documentos con la API REST de Prompt Shields. | 25 |
| [Middleware de agentes](https://workshop-agent.cajaturbo.com/region/08-muralla-de-guardrails/03-middleware-de-agentes) | Conecta los moderadores al agente con un agent middleware que revisa la entrada antes del modelo y la salida antes del cliente. | 30 |
| [Validación de salidas](https://workshop-agent.cajaturbo.com/region/08-muralla-de-guardrails/04-validacion-de-salidas) | Pide al agente una clasificación en JSON, valídala con Pydantic y reintenta mostrándole el error si no cumple el esquema. | 25 |
| [Human-in-the-loop](https://workshop-agent.cajaturbo.com/region/08-muralla-de-guardrails/05-human-in-the-loop) | Audita cada tool que ejecuta el agente con un function middleware y cierra el módulo con los tests de guardrails. | 20 |

## Ejecuta esta rama

```bash
git clone -b 08-guardrails https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git soporte-tienda
cd soporte-tienda
uv sync
cp .env.example .env
uv run pytest
```

Los tests usan un modelo simulado y pasan sin Azure. Para conversar con el agente real, completa `FOUNDRY_PROJECT_ENDPOINT` y `FOUNDRY_MODEL` en `.env` y ejecuta `az login`.

## ¿Tu código no coincide?

Desde tu carpeta `soporte-tienda`, con tus cambios guardados en un commit:

```bash
git remote add curso https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git   # solo la primera vez
git fetch curso
git diff HEAD curso/08-guardrails -- . ':!.github/README.md'
```

Para ver solo lo que cambia en este módulo: [comparar 07-multiagente con 08-guardrails](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/compare/07-multiagente...08-guardrails).

## Jefe del módulo: El Jailbreaker

**Reto:** Agente que bloquea jailbreaks y datos sensibles.

Véncelo [en la plataforma](https://workshop-agent.cajaturbo.com/region/08-muralla-de-guardrails) y gana la insignia **Guardián**.

## Para profundizar

- [Azure AI Content Safety](https://learn.microsoft.com/es-es/azure/ai-services/content-safety/)
- [Prompt Shields](https://learn.microsoft.com/es-es/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Middleware en Agent Framework](https://learn.microsoft.com/es-es/agent-framework/agents/middleware/)

---

Curso creado por [Joseph Esteban](https://github.com/jesteban19) · [LinkedIn](https://www.linkedin.com/in/josephesteban/) · [YouTube](https://www.youtube.com/c/JosephEstebanCarrasco) · [TikTok](https://www.tiktok.com/@josephestebandev)
