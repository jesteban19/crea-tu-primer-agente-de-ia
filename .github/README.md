# Módulo 10 · Ciudadela de Monitoreo

[← 09 · Torre de Observabilidad](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/09-observabilidad) · [Todos los módulos](https://github.com/jesteban19/crea-tu-primer-agente-de-ia#-el-mapa-12-módulos-12-ramas) · [11 · Jefe Final →](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/11-proyecto-final)

Mide la calidad y el costo de tu agente con evaluaciones, dashboards y alertas, y califícalo con un juez local en Foundry Local.

> Esta rama es el proyecto `soporte-tienda` **tal como queda al terminar el módulo 10**.
> ¿Vas a empezar este módulo? Parte de la rama [`09-observabilidad`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/09-observabilidad).

### [▶ Seguir este módulo en la plataforma](https://workshop-agent.cajaturbo.com/region/10-ciudadela-de-monitoreo)

## Qué construyes

Conjunto dorado, F1, acierto de tools, costo, alertas y juez local con Foundry Local.

| Lección | Qué haces | Min |
| --- | --- | ---: |
| [Evaluaciones con Azure AI Evaluation SDK](https://workshop-agent.cajaturbo.com/region/10-ciudadela-de-monitoreo/01-evaluaciones-con-azure-ai-evaluation-sdk) | Crea un conjunto dorado de consultas de la tienda y evalúa al agente con F1 y acierto de tools usando azure-ai-evaluation. | 35 |
| [Métricas de calidad y costo](https://workshop-agent.cajaturbo.com/region/10-ciudadela-de-monitoreo/02-metricas-de-calidad-y-costo) | Calcula el costo de cada respuesta a partir de los tokens y entiende qué métrica responde qué pregunta. | 25 |
| [Dashboards](https://workshop-agent.cajaturbo.com/region/10-ciudadela-de-monitoreo/03-dashboards) | Genera un reporte en Markdown con el resumen y cada caso, y agrega el comando soporte evaluar. | 20 |
| [Alertas](https://workshop-agent.cajaturbo.com/region/10-ciudadela-de-monitoreo/04-alertas) | Define umbrales de calidad, latencia y costo: si no se cumplen, soporte evaluar sale con código 1 y el CI falla. | 25 |
| [Juez local con Foundry Local](https://workshop-agent.cajaturbo.com/region/10-ciudadela-de-monitoreo/05-juez-local-con-foundry-local) | Califica las respuestas con un modelo que corre en tu máquina con Foundry Local: un juez de chat con azure-ai-evaluation y un juez con la Decision API (preview). | 35 |

## Ejecuta esta rama

```bash
git clone -b 10-evaluacion https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git soporte-tienda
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
git diff HEAD curso/10-evaluacion -- . ':!.github/README.md'
```

Para ver solo lo que cambia en este módulo: [comparar 09-observabilidad con 10-evaluacion](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/compare/09-observabilidad...10-evaluacion).

## Jefe del módulo: El Oráculo de Métricas

**Reto:** Dashboard con alerta de calidad.

Véncelo [en la plataforma](https://workshop-agent.cajaturbo.com/region/10-ciudadela-de-monitoreo) y gana la insignia **Centinela**.

## Para profundizar

- [Azure AI Evaluation SDK](https://learn.microsoft.com/es-es/azure/ai-foundry/how-to/develop/evaluate-sdk)
- [Evaluadores integrados](https://learn.microsoft.com/es-es/azure/ai-foundry/concepts/observability)
- [Alertas de Azure Monitor](https://learn.microsoft.com/es-es/azure/azure-monitor/alerts/alerts-overview)
- [Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started)
- [SDK de Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)

---

Curso creado por [Joseph Esteban](https://github.com/jesteban19) · [LinkedIn](https://www.linkedin.com/in/josephesteban/) · [YouTube](https://www.youtube.com/c/JosephEstebanCarrasco) · [TikTok](https://www.tiktok.com/@josephestebandev)
