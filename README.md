# Soporte de Tienda Pixel

Agente de soporte construido paso a paso en **Workshop First Agent** con Python,
Microsoft Agent Framework y Azure AI Foundry.

## Empezar

```bash
uv sync
cp .env.example .env   # completa FOUNDRY_PROJECT_ENDPOINT y FOUNDRY_MODEL
az login
uv run pytest
```

## Comandos

| Comando | Qué hace |
| --- | --- |
| `uv run soporte pedido A1002` | Muestra un pedido |
| `uv run soporte chat --cliente ana@correo.com` | Chat con memoria, tools, MCP y aprobaciones |
| `uv run soporte equipo "¿Dónde está A1002?"` | Triaje multiagente (handoff) |
| `uv run soporte evaluar` | Evaluación con el conjunto dorado |
| `uv run soporte evaluar --juez foundry-local` | Con un juez local (`uv sync --group local`) |
| `uv run soporte-api` | API HTTP en http://localhost:8000 |

## Arquitectura

```
src/soporte/
  dominio/       reglas del negocio (sin dependencias externas)
  aplicacion/    casos de uso, agente, tools, memoria, guardrails, equipo
  adaptadores/   Foundry, JSON, MCP, Content Safety, telemetría…
  entrada/       CLI y API HTTP
  evaluacion/    métricas, jueces y alertas
  contenedor.py  composición: el único lugar que elige adaptadores
```

El despliegue está en [DESPLIEGUE.md](DESPLIEGUE.md).
