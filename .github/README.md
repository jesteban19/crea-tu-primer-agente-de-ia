# Módulo 05 · Armería de Tools

[← 04 · Forja del Primer Agente](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/04-primer-agente) · [Todos los módulos](https://github.com/jesteban19/crea-tu-primer-agente-de-ia#-el-mapa-12-módulos-12-ramas) · [06 · Biblioteca de la Memoria →](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/06-memoria)

Dale herramientas a tu agente: function tools, tools alojadas, servidores MCP y aprobación humana antes de ejecutar.

> Esta rama es el proyecto `soporte-tienda` **tal como queda al terminar el módulo 05**.
> ¿Vas a empezar este módulo? Parte de la rama [`04-primer-agente`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/04-primer-agente).

### [▶ Seguir este módulo en la plataforma](https://workshop-agent.cajaturbo.com/region/05-armeria-de-tools)

## Qué construyes

Tools de pedidos, catálogo por MCP y reembolsos con aprobación humana.

| Lección | Qué haces | Min |
| --- | --- | ---: |
| [Function tools](https://workshop-agent.cajaturbo.com/region/05-armeria-de-tools/01-function-tools) | Convierte los casos de uso de ServicioPedidos en tools que el agente puede pedir ejecutar. | 30 |
| [Tools alojadas en Foundry](https://workshop-agent.cajaturbo.com/region/05-armeria-de-tools/02-tools-alojadas) | Conoce las tools que se ejecutan en Azure AI Foundry, como Code Interpreter y Web Search, y cuándo conviene usarlas. | 20 |
| [Servidores MCP](https://workshop-agent.cajaturbo.com/region/05-armeria-de-tools/03-servidores-mcp) | Expón el catálogo de productos como un servidor MCP local y conéctalo al chat del agente. | 30 |
| [Aprobación humana de tools](https://workshop-agent.cajaturbo.com/region/05-armeria-de-tools/04-aprobacion-humana-de-tools) | Pausa el agente antes de registrar un reembolso, pide la aprobación de una persona y cierra el módulo con sus tests. | 25 |

## Ejecuta esta rama

```bash
git clone -b 05-tools https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git soporte-tienda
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
git diff HEAD curso/05-tools -- . ':!.github/README.md'
```

Para ver solo lo que cambia en este módulo: [comparar 04-primer-agente con 05-tools](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/compare/04-primer-agente...05-tools).

## Jefe del módulo: El Mimic de las Tools

**Reto:** Agente con 3 tools propias.

Véncelo [en la plataforma](https://workshop-agent.cajaturbo.com/region/05-armeria-de-tools) y gana la insignia **Armero**.

## Para profundizar

- [Tools en Agent Framework](https://learn.microsoft.com/es-es/agent-framework/agents/tools/)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [Herramientas de Foundry Agent Service](https://learn.microsoft.com/es-es/azure/ai-foundry/agents/how-to/tools/overview)

---

Curso creado por [Joseph Esteban](https://github.com/jesteban19) · [LinkedIn](https://www.linkedin.com/in/josephesteban/) · [YouTube](https://www.youtube.com/c/JosephEstebanCarrasco) · [TikTok](https://www.tiktok.com/@josephestebandev)
