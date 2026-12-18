# Módulo 02 · Taller del Artesano

[← 01 · Aldea Python](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/01-python) · [Todos los módulos](https://github.com/jesteban19/crea-tu-primer-agente-de-ia#-el-mapa-12-módulos-12-ramas) · [03 · Bosque Hexagonal →](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/03-hexagonal)

Trabaja como un profesional: Git flow y pull requests, pytest, ruff, logging, manejo de secretos y principios SOLID básicos.

> Esta rama es el proyecto `soporte-tienda` **tal como queda al terminar el módulo 02**.
> ¿Vas a empezar este módulo? Parte de la rama [`01-python`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/01-python).

### [▶ Seguir este módulo en la plataforma](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano)

## Qué construyes

CI, pre-commit, fixtures, ruff estricto, logging, secretos y exportadores SOLID.

| Lección | Qué haces | Min |
| --- | --- | ---: |
| [Git flow y pull requests](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano/01-git-flow-y-pull-requests) | Trabaja en ramas, abre pull requests con una plantilla y deja que GitHub Actions ejecute los tests en cada cambio. | 25 |
| [Tests con pytest](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano/02-tests-con-pytest) | Comparte fixtures con conftest.py, usa parametrize, captura logs con caplog y mide la cobertura. | 30 |
| [Ruff y estilo](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano/03-ruff-y-estilo) | Activa reglas de seguridad, nombres y simplificación en ruff y automatízalas con pre-commit. | 20 |
| [Logging](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano/04-logging) | Configura logging una sola vez y registra lo que pasa en el servicio con niveles y mensajes útiles. | 20 |
| [Manejo de secretos](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano/05-manejo-de-secretos) | Carga la configuración en un dataclass inmutable, oculta los secretos al imprimir y falla temprano si falta uno. | 20 |
| [SOLID básico](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano/06-solid-basico) | Agrega exportadores de reportes en JSON y CSV siguiendo SOLID y cierra el módulo con el CI en verde. | 25 |

## Ejecuta esta rama

```bash
git clone -b 02-artesano https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git soporte-tienda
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
git diff HEAD curso/02-artesano -- . ':!.github/README.md'
```

Para ver solo lo que cambia en este módulo: [comparar 01-python con 02-artesano](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/compare/01-python...02-artesano).

## Jefe del módulo: El Linter Implacable

**Reto:** PR revisado con CI verde.

Véncelo [en la plataforma](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano) y gana la insignia **Artesano**.

## Para profundizar

- [Documentación de pytest](https://docs.pytest.org/en/stable/)
- [Ruff](https://docs.astral.sh/ruff/)
- [GitHub Actions](https://learn.microsoft.com/es-es/training/modules/introduction-to-github-actions/)

---

Curso creado por [Joseph Esteban](https://github.com/jesteban19) · [LinkedIn](https://www.linkedin.com/in/josephesteban/) · [YouTube](https://www.youtube.com/c/JosephEstebanCarrasco) · [TikTok](https://www.tiktok.com/@josephestebandev)
