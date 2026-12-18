# Módulo 07 · Consejo Multiagente

[← 06 · Biblioteca de la Memoria](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/06-memoria) · [Todos los módulos](https://github.com/jesteban19/crea-tu-primer-agente-de-ia#-el-mapa-12-módulos-12-ramas) · [08 · Muralla de Guardrails →](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/08-guardrails)

Coordina varios agentes con workflows: secuencial, concurrente, handoff, group chat y checkpoints.

> Esta rama es el proyecto `soporte-tienda` **tal como queda al terminar el módulo 07**.
> ¿Vas a empezar este módulo? Parte de la rama [`06-memoria`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/06-memoria).

### [▶ Seguir este módulo en la plataforma](https://workshop-agent.cajaturbo.com/region/07-consejo-multiagente)

## Qué construyes

Triaje con handoff, redacción secuencial, análisis concurrente y comité.

| Lección | Qué haces | Min |
| --- | --- | ---: |
| [Workflows secuenciales](https://workshop-agent.cajaturbo.com/region/07-consejo-multiagente/01-workflows-secuenciales) | Arma el equipo de soporte: miembros especializados y un workflow secuencial donde un redactor escribe el correo y un revisor ajusta el tono. | 30 |
| [Concurrencia](https://workshop-agent.cajaturbo.com/region/07-consejo-multiagente/02-concurrencia) | Analiza un reclamo con tres expertos a la vez (logística, finanzas y legal) y junta sus opiniones. | 25 |
| [Handoff](https://workshop-agent.cajaturbo.com/region/07-consejo-multiagente/03-handoff) | Un agente de triaje deriva cada consulta al especialista de pedidos o de devoluciones, cada uno con sus propias tools. | 30 |
| [Group chat](https://workshop-agent.cajaturbo.com/region/07-consejo-multiagente/04-group-chat) | Un comité de reembolsos debate por turnos (defensor del cliente y auditor) antes de decidir un caso difícil. | 25 |
| [Checkpoints](https://workshop-agent.cajaturbo.com/region/07-consejo-multiagente/05-checkpoints) | Guarda el estado del workflow en cada paso con FileCheckpointStorage y cierra el módulo con los tests del equipo. | 25 |

## Ejecuta esta rama

```bash
git clone -b 07-multiagente https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git soporte-tienda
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
git diff HEAD curso/07-multiagente -- . ':!.github/README.md'
```

Para ver solo lo que cambia en este módulo: [comparar 06-memoria con 07-multiagente](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/compare/06-memoria...07-multiagente).

## Jefe del módulo: El Consejo Discordante

**Reto:** Equipo de 3 agentes coordinados.

Véncelo [en la plataforma](https://workshop-agent.cajaturbo.com/region/07-consejo-multiagente) y gana la insignia **Estratega**.

## Para profundizar

- [Workflows de Agent Framework](https://learn.microsoft.com/es-es/agent-framework/workflows/)
- [Orquestaciones](https://learn.microsoft.com/es-es/agent-framework/workflows/orchestrations/)

---

Curso creado por [Joseph Esteban](https://github.com/jesteban19) · [LinkedIn](https://www.linkedin.com/in/josephesteban/) · [YouTube](https://www.youtube.com/c/JosephEstebanCarrasco) · [TikTok](https://www.tiktok.com/@josephestebandev)
