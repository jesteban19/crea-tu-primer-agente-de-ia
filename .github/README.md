# Módulo 01 · Aldea Python

[← 00 · Campamento base](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/00-entorno) · [Todos los módulos](https://github.com/jesteban19/crea-tu-primer-agente-de-ia#-el-mapa-12-módulos-12-ramas) · [02 · Taller del Artesano →](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/02-artesano)

Domina los fundamentos de Python que usarás en cada agente: tipos, funciones, clases, módulos, excepciones, async/await y Pydantic.

> Esta rama es el proyecto `soporte-tienda` **tal como queda al terminar el módulo 01**.
> ¿Vas a empezar este módulo? Parte de la rama [`00-entorno`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/00-entorno).

### [▶ Seguir este módulo en la plataforma](https://workshop-agent.cajaturbo.com/region/01-aldea-python)

## Qué construyes

Pedidos con Pydantic, excepciones, repositorio con Protocol, async y CLI.

| Lección | Qué haces | Min |
| --- | --- | ---: |
| [Tipos y estructuras de datos](https://workshop-agent.cajaturbo.com/region/01-aldea-python/01-tipos-y-estructuras) | Modela los pedidos de Tienda Pixel: listas, diccionarios, enums y clases con tipos. | 20 |
| [Funciones y clases](https://workshop-agent.cajaturbo.com/region/01-aldea-python/02-funciones-y-clases) | Escribe ServicioPedidos: una clase con métodos para buscar pedidos, filtrar por cliente y aplicar la política de devoluciones. | 25 |
| [Módulos, paquetes y type hints](https://workshop-agent.cajaturbo.com/region/01-aldea-python/03-modulos-y-type-hints) | Separa el acceso a datos en repositorio.py y define su contrato con typing.Protocol. | 20 |
| [Excepciones](https://workshop-agent.cajaturbo.com/region/01-aldea-python/04-excepciones) | Crea errores del dominio y amplía la CLI con subcomandos que los manejan sin romper el programa. | 20 |
| [async / await](https://workshop-agent.cajaturbo.com/region/01-aldea-python/05-async-await) | Avisa a varios clientes a la vez con asyncio.gather y prueba código async con pytest-asyncio. | 25 |
| [Pydantic](https://workshop-agent.cajaturbo.com/region/01-aldea-python/06-pydantic) | Valida datos con Pydantic, prueba los casos inválidos con parametrize y cierra el módulo con 13 tests en verde. | 25 |

## Ejecuta esta rama

```bash
git clone -b 01-python https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git soporte-tienda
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
git diff HEAD curso/01-python -- . ':!.github/README.md'
```

Para ver solo lo que cambia en este módulo: [comparar 00-entorno con 01-python](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/compare/00-entorno...01-python).

## Jefe del módulo: La Serpiente Tipada

**Reto:** CLI de tareas tipada con tests.

Véncelo [en la plataforma](https://workshop-agent.cajaturbo.com/region/01-aldea-python) y gana la insignia **Pythonista**.

## Para profundizar

- [Tutorial oficial de Python](https://docs.python.org/es/3/tutorial/)
- [Documentación de Pydantic](https://docs.pydantic.dev/latest/)
- [Python en VS Code](https://learn.microsoft.com/es-es/training/paths/beginner-python/)

---

Curso creado por [Joseph Esteban](https://github.com/jesteban19) · [LinkedIn](https://www.linkedin.com/in/josephesteban/) · [YouTube](https://www.youtube.com/c/JosephEstebanCarrasco) · [TikTok](https://www.tiktok.com/@josephestebandev)
