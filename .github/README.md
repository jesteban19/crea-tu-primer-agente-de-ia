# Módulo 09 · Torre de Observabilidad

[← 08 · Muralla de Guardrails](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/08-guardrails) · [Todos los módulos](https://github.com/jesteban19/crea-tu-primer-agente-de-ia#-el-mapa-12-módulos-12-ramas) · [10 · Ciudadela de Monitoreo →](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/10-evaluacion)

Observa lo que hace tu agente: OpenTelemetry en Agent Framework, tracing en Foundry, Application Insights y logs estructurados.

> Esta rama es el proyecto `soporte-tienda` **tal como queda al terminar el módulo 09**.
> ¿Vas a empezar este módulo? Parte de la rama [`08-guardrails`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/08-guardrails).

### [▶ Seguir este módulo en la plataforma](https://workshop-agent.cajaturbo.com/region/09-torre-de-observabilidad)

## Qué construyes

OpenTelemetry: spans propios, métricas de negocio y logs JSON con trace_id.

| Lección | Qué haces | Min |
| --- | --- | ---: |
| [OpenTelemetry en Agent Framework](https://workshop-agent.cajaturbo.com/region/09-torre-de-observabilidad/01-opentelemetry-en-agent-framework) | Activa la telemetría de Agent Framework con OpenTelemetry y mira las trazas del agente en el dashboard de Aspire. | 30 |
| [Spans propios y árbol de trazas](https://workshop-agent.cajaturbo.com/region/09-torre-de-observabilidad/02-tracing-en-foundry) | Agrega spans propios con atributos de negocio y pruébalos con un exportador de OpenTelemetry en memoria. | 25 |
| [Application Insights y métricas](https://workshop-agent.cajaturbo.com/region/09-torre-de-observabilidad/03-application-insights) | Cuenta tools ejecutadas y bloqueos de guardrails con métricas propias y envía todo a Application Insights. | 30 |
| [Logs estructurados](https://workshop-agent.cajaturbo.com/region/09-torre-de-observabilidad/04-logs-estructurados) | Emite logs en JSON con trace_id y span_id para saltar del log a la traza, y cierra el módulo con sus tests. | 20 |

## Ejecuta esta rama

```bash
git clone -b 09-observabilidad https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git soporte-tienda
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
git diff HEAD curso/09-observabilidad -- . ':!.github/README.md'
```

Para ver solo lo que cambia en este módulo: [comparar 08-guardrails con 09-observabilidad](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/compare/08-guardrails...09-observabilidad).

## Jefe del módulo: El Espectro sin Trazas

**Reto:** Traza completa de una conversación.

Véncelo [en la plataforma](https://workshop-agent.cajaturbo.com/region/09-torre-de-observabilidad) y gana la insignia **Vigía**.

## Para profundizar

- [Observabilidad en Agent Framework](https://learn.microsoft.com/es-es/agent-framework/agents/observability)
- [Application Insights](https://learn.microsoft.com/es-es/azure/azure-monitor/app/app-insights-overview)
- [OpenTelemetry en Azure Monitor](https://learn.microsoft.com/es-es/azure/azure-monitor/app/opentelemetry-enable?tabs=python)

---

Curso creado por [Joseph Esteban](https://github.com/jesteban19) · [LinkedIn](https://www.linkedin.com/in/josephesteban/) · [YouTube](https://www.youtube.com/c/JosephEstebanCarrasco) · [TikTok](https://www.tiktok.com/@josephestebandev)
