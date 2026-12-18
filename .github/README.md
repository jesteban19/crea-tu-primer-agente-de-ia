# Módulo 03 · Bosque Hexagonal

[← 02 · Taller del Artesano](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/02-artesano) · [Todos los módulos](https://github.com/jesteban19/crea-tu-primer-agente-de-ia#-el-mapa-12-módulos-12-ramas) · [04 · Forja del Primer Agente →](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/04-primer-agente)

Aprende a estructurar un proyecto de agentes con puertos y adaptadores, para cambiar de modelo o de tool sin reescribir tu lógica.

> Esta rama es el proyecto `soporte-tienda` **tal como queda al terminar el módulo 03**.
> ¿Vas a empezar este módulo? Parte de la rama [`02-artesano`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/02-artesano).

### [▶ Seguir este módulo en la plataforma](https://workshop-agent.cajaturbo.com/region/03-bosque-hexagonal)

## Qué construyes

El mismo proyecto en capas: dominio, aplicación, adaptadores y entrada.

| Lección | Qué haces | Min |
| --- | --- | ---: |
| [¿Por qué necesitamos arquitectura?](https://workshop-agent.cajaturbo.com/region/03-bosque-hexagonal/01-por-que-arquitectura) | Antes de conectar un modelo de IA, ordena soporte-tienda para que cambiar de modelo, de base de datos o de interfaz no rompa el negocio. | 10 |
| [Capas: dominio, aplicación e infraestructura](https://workshop-agent.cajaturbo.com/region/03-bosque-hexagonal/02-capas) | Mueve los archivos a sus capas con git mv y separa las políticas del negocio como funciones puras. | 20 |
| [Puertos y adaptadores](https://workshop-agent.cajaturbo.com/region/03-bosque-hexagonal/03-puertos-y-adaptadores) | Define los puertos de la aplicación (repositorio, modelo de lenguaje, notificador) y sus adaptadores, incluido un modelo simulado. | 30 |
| [Inyección de dependencias sin framework](https://workshop-agent.cajaturbo.com/region/03-bosque-hexagonal/04-inyeccion-de-dependencias) | Los casos de uso reciben sus dependencias por el constructor y un único contenedor arma la aplicación. | 25 |
| [Estructura base de un proyecto de agentes](https://workshop-agent.cajaturbo.com/region/03-bosque-hexagonal/05-estructura-base) | Conecta la CLI al contenedor, actualiza los tests y protege la arquitectura con un test automático. | 30 |

## Ejecuta esta rama

```bash
git clone -b 03-hexagonal https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git soporte-tienda
cd soporte-tienda
uv sync
cp .env.example .env
uv run pytest
```

## ¿Tu código no coincide?

Desde tu carpeta `soporte-tienda`, con tus cambios guardados en un commit:

```bash
git remote add curso https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git   # solo la primera vez
git fetch curso
git diff HEAD curso/03-hexagonal -- . ':!.github/README.md'
```

Para ver solo lo que cambia en este módulo: [comparar 02-artesano con 03-hexagonal](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/compare/02-artesano...03-hexagonal).

## Jefe del módulo: El Gólem Acoplado

**Reto:** Construye un esqueleto hexagonal con un LLM simulado (fake adapter) y tests que pasen sin conexión a Azure.

Véncelo [en la plataforma](https://workshop-agent.cajaturbo.com/region/03-bosque-hexagonal) y gana la insignia **Arquitecto**.

## Para profundizar

- [Azure Architecture Center](https://learn.microsoft.com/es-es/azure/architecture/)
- [Microsoft Agent Framework](https://learn.microsoft.com/es-es/agent-framework/)

---

Curso creado por [Joseph Esteban](https://github.com/jesteban19) · [LinkedIn](https://www.linkedin.com/in/josephesteban/) · [YouTube](https://www.youtube.com/c/JosephEstebanCarrasco) · [TikTok](https://www.tiktok.com/@josephestebandev)
