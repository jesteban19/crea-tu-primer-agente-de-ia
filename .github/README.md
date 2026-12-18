# Módulo 11 · Jefe Final

[← 10 · Ciudadela de Monitoreo](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/10-evaluacion) · [Todos los módulos](https://github.com/jesteban19/crea-tu-primer-agente-de-ia#-el-mapa-12-módulos-12-ramas)

Lleva un agente a producción de punta a punta: guardrails, trazas, monitoreo y despliegue.

> Esta rama es el proyecto `soporte-tienda` **tal como queda al terminar el módulo 11**.
> ¿Vas a empezar este módulo? Parte de la rama [`10-evaluacion`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/10-evaluacion).

### [▶ Seguir este módulo en la plataforma](https://workshop-agent.cajaturbo.com/region/11-jefe-final)

## Qué construyes

API con FastAPI, aprobaciones por HTTP, Docker y despliegue en Container Apps.

| Lección | Qué haces | Min |
| --- | --- | ---: |
| [Diseño del proyecto](https://workshop-agent.cajaturbo.com/region/11-jefe-final/01-diseno-del-proyecto) | Repasa la arquitectura completa de soporte-tienda y prepárala para producción con DefaultAzureCredential. | 30 |
| [Implementación](https://workshop-agent.cajaturbo.com/region/11-jefe-final/02-implementacion) | Expón el agente como API con FastAPI: sesiones por cliente, validación de entrada y aprobación de reembolsos por HTTP. | 45 |
| [Despliegue](https://workshop-agent.cajaturbo.com/region/11-jefe-final/03-despliegue) | Empaqueta el agente en una imagen Docker, agrega la puerta de evaluación y despliégalo en Azure Container Apps con identidad administrada. | 45 |

## Ejecuta esta rama

```bash
git clone -b 11-proyecto-final https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git soporte-tienda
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
git diff HEAD curso/11-proyecto-final -- . ':!.github/README.md'
```

Para ver solo lo que cambia en este módulo: [comparar 10-evaluacion con 11-proyecto-final](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/compare/10-evaluacion...11-proyecto-final).

## Jefe del módulo: El Arquitecto Caído

**Reto:** Agente en producción con guardrails, trazas y monitoreo.

Véncelo [en la plataforma](https://workshop-agent.cajaturbo.com/region/11-jefe-final) y gana la insignia **Leyenda**.

## Para profundizar

- [Azure Container Apps](https://learn.microsoft.com/es-es/azure/container-apps/)
- [Identidades administradas](https://learn.microsoft.com/es-es/entra/identity/managed-identities-azure-resources/overview)
- [Microsoft Agent Framework](https://learn.microsoft.com/es-es/agent-framework/)

---

Curso creado por [Joseph Esteban](https://github.com/jesteban19) · [LinkedIn](https://www.linkedin.com/in/josephesteban/) · [YouTube](https://www.youtube.com/c/JosephEstebanCarrasco) · [TikTok](https://www.tiktok.com/@josephestebandev)
