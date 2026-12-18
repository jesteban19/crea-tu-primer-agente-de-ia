# Módulo 04 · Forja del Primer Agente

[← 03 · Bosque Hexagonal](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/03-hexagonal) · [Todos los módulos](https://github.com/jesteban19/crea-tu-primer-agente-de-ia#-el-mapa-12-módulos-12-ramas) · [05 · Armería de Tools →](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/05-tools)

Crea tu primer agente con Microsoft Agent Framework sobre Azure AI Foundry: proyecto, despliegue de modelo, instrucciones, ejecución y streaming.

> Esta rama es el proyecto `soporte-tienda` **tal como queda al terminar el módulo 04**.
> ¿Vas a empezar este módulo? Parte de la rama [`03-hexagonal`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/03-hexagonal).

### [▶ Seguir este módulo en la plataforma](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente)

## Qué construyes

El agente de soporte con Agent Framework y Foundry: instrucciones, streaming y sesiones.

| Lección | Qué haces | Min |
| --- | --- | ---: |
| [Tu proyecto en Azure AI Foundry](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente/01-proyecto-en-azure-ai-foundry) | Crea un proyecto en Azure AI Foundry y agrega su endpoint a la configuración de soporte-tienda, validado al arrancar. | 25 |
| [Desplegar un modelo](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente/02-desplegar-un-modelo) | Despliega un modelo de chat, instala Agent Framework y crea el adaptador que conecta soporte-tienda con Foundry. | 20 |
| [Tu primer agente](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente/03-tu-primer-agente) | Crea el agente de soporte con Agent Framework, conéctalo en el contenedor y pregúntale desde la terminal. | 25 |
| [Instrucciones](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente/04-instrucciones) | Escribe las instrucciones del agente de soporte como un contrato de comportamiento y pruébalas con un chat client simulado. | 20 |
| [Streaming](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente/05-streaming) | Muestra la respuesta a medida que el modelo la genera con un chat interactivo en la terminal. | 20 |
| [Sesiones: la memoria de la conversación](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente/06-threads) | Usa una sesión para que el agente recuerde la conversación y cierra el módulo con todos los tests en verde. | 20 |

## Ejecuta esta rama

```bash
git clone -b 04-primer-agente https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git soporte-tienda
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
git diff HEAD curso/04-primer-agente -- . ':!.github/README.md'
```

Para ver solo lo que cambia en este módulo: [comparar 03-hexagonal con 04-primer-agente](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/compare/03-hexagonal...04-primer-agente).

## Jefe del módulo: El Herrero de Prompts

**Reto:** Agente tutor que responde en streaming.

Véncelo [en la plataforma](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente) y gana la insignia **Forjador**.

## Para profundizar

- [Microsoft Agent Framework](https://learn.microsoft.com/es-es/agent-framework/)
- [Tu primer agente](https://learn.microsoft.com/es-es/agent-framework/get-started/your-first-agent)
- [Azure AI Foundry](https://learn.microsoft.com/es-es/azure/ai-foundry/)

---

Curso creado por [Joseph Esteban](https://github.com/jesteban19) · [LinkedIn](https://www.linkedin.com/in/josephesteban/) · [YouTube](https://www.youtube.com/c/JosephEstebanCarrasco) · [TikTok](https://www.tiktok.com/@josephestebandev)
