# Módulo 00 · Campamento base

[Todos los módulos](https://github.com/jesteban19/crea-tu-primer-agente-de-ia#-el-mapa-12-módulos-12-ramas) · [01 · Aldea Python →](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/01-python)

Prepara tu equipo de aventurero: Python, Git, entornos virtuales, variables de entorno y Azure CLI. Sin un buen campamento, ninguna expedición llega lejos.

> Esta rama es el proyecto `soporte-tienda` **tal como queda al terminar el módulo 00**.
> Es el primer módulo: empieza con una carpeta vacía y usa esta rama para comparar.

### [▶ Seguir este módulo en la plataforma](https://workshop-agent.cajaturbo.com/region/00-campamento-base)

## Qué construyes

Proyecto soporte-tienda con uv, configuración por .env y el comando `soporte`.

| Lección | Qué haces | Min |
| --- | --- | ---: |
| [Instalar Python 3.12+ y uv](https://workshop-agent.cajaturbo.com/region/00-campamento-base/01-instalar-python) | Conoce el proyecto que vas a construir durante todo el taller e instala Python 3.12 y uv. | 15 |
| [Git y GitHub](https://workshop-agent.cajaturbo.com/region/00-campamento-base/02-git-y-github) | Crea la carpeta del proyecto soporte-tienda, inicializa Git con un .gitignore y súbelo a GitHub. | 20 |
| [VS Code](https://workshop-agent.cajaturbo.com/region/00-campamento-base/03-vscode) | Prepara VS Code con las extensiones de Python y Ruff para trabajar en soporte-tienda. | 10 |
| [Entornos virtuales con uv](https://workshop-agent.cajaturbo.com/region/00-campamento-base/04-entornos-virtuales-uv) | Crea el pyproject.toml de soporte-tienda, el paquete src/soporte y el entorno virtual con uv. | 25 |
| [Variables de entorno, primer comando y primer test](https://workshop-agent.cajaturbo.com/region/00-campamento-base/05-variables-de-entorno) | Lee la configuración desde .env, crea el comando soporte y escribe el primer test con pytest. | 15 |
| [Azure CLI y suscripción](https://workshop-agent.cajaturbo.com/region/00-campamento-base/06-azure-cli) | Instala Azure CLI e inicia sesión: desde el módulo 04 el agente usará tu identidad, sin claves en el código. | 20 |

## Ejecuta esta rama

```bash
git clone -b 00-entorno https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git soporte-tienda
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
git diff HEAD curso/00-entorno -- . ':!.github/README.md'
```

## Jefe del módulo: El Guardián del Entorno

**Reto:** Repo clonado con entorno activo y un "hola mundo" pasando en pytest.

Véncelo [en la plataforma](https://workshop-agent.cajaturbo.com/region/00-campamento-base) y gana la insignia **Campamento**.

## Para profundizar

- [Python en Microsoft Learn](https://learn.microsoft.com/es-es/training/paths/beginner-python/)
- [Instalar Azure CLI](https://learn.microsoft.com/es-es/cli/azure/install-azure-cli)

---

Curso creado por [Joseph Esteban](https://github.com/jesteban19) · [LinkedIn](https://www.linkedin.com/in/josephesteban/) · [YouTube](https://www.youtube.com/c/JosephEstebanCarrasco) · [TikTok](https://www.tiktok.com/@josephestebandev)
