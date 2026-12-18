# Módulo 06 · Biblioteca de la Memoria

[← 05 · Armería de Tools](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/05-tools) · [Todos los módulos](https://github.com/jesteban19/crea-tu-primer-agente-de-ia#-el-mapa-12-módulos-12-ramas) · [07 · Consejo Multiagente →](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/07-multiagente)

Haz que tu agente recuerde: threads persistentes, context providers y RAG con Azure AI Search.

> Esta rama es el proyecto `soporte-tienda` **tal como queda al terminar el módulo 06**.
> ¿Vas a empezar este módulo? Parte de la rama [`05-tools`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/05-tools).

### [▶ Seguir este módulo en la plataforma](https://workshop-agent.cajaturbo.com/region/06-biblioteca-de-la-memoria)

## Qué construyes

Historial persistente, perfil del cliente y RAG con las políticas de la tienda.

| Lección | Qué haces | Min |
| --- | --- | ---: |
| [Conversaciones persistentes](https://workshop-agent.cajaturbo.com/region/06-biblioteca-de-la-memoria/01-threads-persistentes) | Guarda el historial de cada cliente en disco con FileHistoryProvider para retomar la conversación después de reiniciar. | 30 |
| [Context providers](https://workshop-agent.cajaturbo.com/region/06-biblioteca-de-la-memoria/02-context-providers) | Escribe tu propio context provider que aprende el nombre y el correo del cliente y se los recuerda al agente. | 30 |
| [RAG con Azure AI Search](https://workshop-agent.cajaturbo.com/region/06-biblioteca-de-la-memoria/03-rag-con-azure-ai-search) | Dale al agente las políticas de la tienda con RAG: primero con búsqueda local en Markdown y luego con Azure AI Search. | 40 |

## Ejecuta esta rama

```bash
git clone -b 06-memoria https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git soporte-tienda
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
git diff HEAD curso/06-memoria -- . ':!.github/README.md'
```

Para ver solo lo que cambia en este módulo: [comparar 05-tools con 06-memoria](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/compare/05-tools...06-memoria).

## Jefe del módulo: El Bibliotecario Olvidadizo

**Reto:** Agente que responde sobre tus documentos.

Véncelo [en la plataforma](https://workshop-agent.cajaturbo.com/region/06-biblioteca-de-la-memoria) y gana la insignia **Bibliotecario**.

## Para profundizar

- [Conversaciones y memoria](https://learn.microsoft.com/es-es/agent-framework/agents/conversations/)
- [Azure AI Search](https://learn.microsoft.com/es-es/azure/search/)
- [RAG en Azure AI Search](https://learn.microsoft.com/es-es/azure/search/retrieval-augmented-generation-overview)

---

Curso creado por [Joseph Esteban](https://github.com/jesteban19) · [LinkedIn](https://www.linkedin.com/in/josephesteban/) · [YouTube](https://www.youtube.com/c/JosephEstebanCarrasco) · [TikTok](https://www.tiktok.com/@josephestebandev)
