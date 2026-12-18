<div align="center">

<a href="https://workshop-agent.cajaturbo.com"><img src="assets/banner.png" alt="Crea tu primer agente de IA, por Joseph Esteban" width="100%"></a>

# Crea tu primer agente de IA, de cero a producción

**Aprende jugando. Programa de verdad. Termina con un agente listo para desplegar en Azure.**

### [🚀 Empieza gratis en workshop-agent.cajaturbo.com](https://workshop-agent.cajaturbo.com)

12 módulos · 58 lecciones · unas 24 horas · 1 proyecto real · 100 % en español

</div>

---

Muchos tutoriales de agentes terminan en un chat que responde «hola». Aquí ese es el punto de partida.

En este curso construyes **un solo proyecto que crece contigo**: el agente de soporte de *Tienda Pixel*. Empieza como una carpeta vacía y termina consultando pedidos, pidiendo aprobación antes de reembolsar, coordinándose con otros agentes y frenando intentos de jailbreak.

Cada módulo es una región de un RPG pixel-art: completas misiones, ganas XP, vences a un jefe y subes en el ranking global.

## 🏆 Lo que sabrás hacer

- **Crear agentes** con Microsoft Agent Framework y Azure AI Foundry.
- **Darles herramientas** propias y por MCP, con aprobación humana en las acciones delicadas.
- **Darles memoria** y hacer que respondan con tus documentos (RAG).
- **Coordinar equipos de agentes** con handoff, concurrencia y group chat.
- **Protegerlos** con guardrails, Content Safety y Prompt Shields.
- **Medirlos** con trazas, métricas, costos y evaluaciones automáticas.
- **Desplegarlos** con FastAPI, Docker y Azure Container Apps.

Y debajo de todo eso, las bases que sostienen un proyecto serio: Python tipado, tests, CI y arquitectura hexagonal.

## 🎯 ¿Es para ti?

**Sí**, si quieres entrar al mundo de los agentes de IA, aunque empieces con Python desde cero. También si ya programas y quieres pasar de la demo a un proyecto con tests, seguridad y observabilidad.

## 🗺️ El mapa: 12 módulos, 12 ramas

Cada rama contiene el proyecto **tal como queda al terminar ese módulo**.

| # | Módulo | Qué queda construido | Código |
| --- | --- | --- | --- |
| **00** | [Campamento base](https://workshop-agent.cajaturbo.com/region/00-campamento-base) | Proyecto soporte-tienda con uv, configuración por .env y el comando `soporte` | [`00-entorno`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/00-entorno) |
| **01** | [Aldea Python](https://workshop-agent.cajaturbo.com/region/01-aldea-python) | Pedidos con Pydantic, excepciones, repositorio con Protocol, async y CLI | [`01-python`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/01-python) |
| **02** | [Taller del Artesano](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano) | CI, pre-commit, fixtures, ruff estricto, logging, secretos y exportadores SOLID | [`02-artesano`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/02-artesano) |
| **03** | [Bosque Hexagonal](https://workshop-agent.cajaturbo.com/region/03-bosque-hexagonal) | El mismo proyecto en capas: dominio, aplicación, adaptadores y entrada | [`03-hexagonal`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/03-hexagonal) |
| **04** | [Forja del Primer Agente](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente) | El agente de soporte con Agent Framework y Foundry: instrucciones, streaming y sesiones | [`04-primer-agente`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/04-primer-agente) |
| **05** | [Armería de Tools](https://workshop-agent.cajaturbo.com/region/05-armeria-de-tools) | Tools de pedidos, catálogo por MCP y reembolsos con aprobación humana | [`05-tools`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/05-tools) |
| **06** | [Biblioteca de la Memoria](https://workshop-agent.cajaturbo.com/region/06-biblioteca-de-la-memoria) | Historial persistente, perfil del cliente y RAG con las políticas de la tienda | [`06-memoria`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/06-memoria) |
| **07** | [Consejo Multiagente](https://workshop-agent.cajaturbo.com/region/07-consejo-multiagente) | Triaje con handoff, redacción secuencial, análisis concurrente y comité | [`07-multiagente`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/07-multiagente) |
| **08** | [Muralla de Guardrails](https://workshop-agent.cajaturbo.com/region/08-muralla-de-guardrails) | Moderación en cadena, Content Safety, Prompt Shields, auditoría y salidas validadas | [`08-guardrails`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/08-guardrails) |
| **09** | [Torre de Observabilidad](https://workshop-agent.cajaturbo.com/region/09-torre-de-observabilidad) | OpenTelemetry: spans propios, métricas de negocio y logs JSON con trace_id | [`09-observabilidad`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/09-observabilidad) |
| **10** | [Ciudadela de Monitoreo](https://workshop-agent.cajaturbo.com/region/10-ciudadela-de-monitoreo) | Conjunto dorado, F1, acierto de tools, costo, alertas y juez local con Foundry Local | [`10-evaluacion`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/10-evaluacion) |
| **11** | [Jefe Final](https://workshop-agent.cajaturbo.com/region/11-jefe-final) | API con FastAPI, aprobaciones por HTTP, Docker y despliegue en Container Apps | [`11-proyecto-final`](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/11-proyecto-final) |

## ⚡ Empieza en 3 pasos

1. **Entra a [la plataforma](https://workshop-agent.cajaturbo.com)** con tu cuenta de GitHub y abre el módulo 00.
2. **Haz fork de este repo** con el botón *Fork* y **desmarca «Copy the `main` branch only»**. Si la dejas marcada, tu fork no tendrá las ramas de los módulos.
3. **Dale una ⭐** para tenerlo a mano y ayudar a que más gente lo encuentre.

Para probar el resultado final en tu máquina necesitas [Git](https://git-scm.com/) y [uv](https://docs.astral.sh/uv/getting-started/installation/):

```bash
git clone -b 11-proyecto-final https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git soporte-tienda
cd soporte-tienda
uv sync
uv run pytest
```

Los tests usan un modelo simulado, así que pasan sin cuenta de Azure.

## 🧭 ¿Te perdiste? Vuelve al camino

Guarda primero lo que tengas con un commit. Luego, desde tu carpeta `soporte-tienda`, conecta este repo una sola vez:

```bash
git remote add curso https://github.com/jesteban19/crea-tu-primer-agente-de-ia.git
git fetch curso
```

**Compara tu código con el del curso** (ejemplo: terminaste el módulo 05):

```bash
git diff HEAD curso/05-tools -- . ':!.github/README.md'
```

**Recupera un solo archivo.** Reemplaza tu versión por la del curso:

```bash
git restore --source=curso/05-tools -- src/soporte/contenedor.py
```

**Empieza un módulo desde un punto seguro.** Para hacer el 05, parte de la rama del 04. Tu trabajo anterior sigue en su rama:

```bash
git switch --no-track -c mi-modulo-05 curso/04-primer-agente
```

## 📚 Temario completo

<details>
<summary><b>00 · Campamento base</b> (venv, uv, Git, .env, Azure CLI)</summary>

Prepara tu equipo de aventurero: Python, Git, entornos virtuales, variables de entorno y Azure CLI. Sin un buen campamento, ninguna expedición llega lejos.

- [Instalar Python 3.12+ y uv](https://workshop-agent.cajaturbo.com/region/00-campamento-base/01-instalar-python)
- [Git y GitHub](https://workshop-agent.cajaturbo.com/region/00-campamento-base/02-git-y-github)
- [VS Code](https://workshop-agent.cajaturbo.com/region/00-campamento-base/03-vscode)
- [Entornos virtuales con uv](https://workshop-agent.cajaturbo.com/region/00-campamento-base/04-entornos-virtuales-uv)
- [Variables de entorno, primer comando y primer test](https://workshop-agent.cajaturbo.com/region/00-campamento-base/05-variables-de-entorno)
- [Azure CLI y suscripción](https://workshop-agent.cajaturbo.com/region/00-campamento-base/06-azure-cli)

**Reto del jefe, El Guardián del Entorno:** Repo clonado con entorno activo y un "hola mundo" pasando en pytest.

[Ver el código](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/00-entorno) · Insignia: **Campamento**

</details>

<details>
<summary><b>01 · Aldea Python</b> (Tipos, clases, async, Pydantic)</summary>

Domina los fundamentos de Python que usarás en cada agente: tipos, funciones, clases, módulos, excepciones, async/await y Pydantic.

- [Tipos y estructuras de datos](https://workshop-agent.cajaturbo.com/region/01-aldea-python/01-tipos-y-estructuras)
- [Funciones y clases](https://workshop-agent.cajaturbo.com/region/01-aldea-python/02-funciones-y-clases)
- [Módulos, paquetes y type hints](https://workshop-agent.cajaturbo.com/region/01-aldea-python/03-modulos-y-type-hints)
- [Excepciones](https://workshop-agent.cajaturbo.com/region/01-aldea-python/04-excepciones)
- [async / await](https://workshop-agent.cajaturbo.com/region/01-aldea-python/05-async-await)
- [Pydantic](https://workshop-agent.cajaturbo.com/region/01-aldea-python/06-pydantic)

**Reto del jefe, La Serpiente Tipada:** CLI de tareas tipada con tests.

[Ver el código](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/01-python) · Insignia: **Pythonista**

</details>

<details>
<summary><b>02 · Taller del Artesano</b> (pytest, ruff, PRs, secretos)</summary>

Trabaja como un profesional: Git flow y pull requests, pytest, ruff, logging, manejo de secretos y principios SOLID básicos.

- [Git flow y pull requests](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano/01-git-flow-y-pull-requests)
- [Tests con pytest](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano/02-tests-con-pytest)
- [Ruff y estilo](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano/03-ruff-y-estilo)
- [Logging](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano/04-logging)
- [Manejo de secretos](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano/05-manejo-de-secretos)
- [SOLID básico](https://workshop-agent.cajaturbo.com/region/02-taller-del-artesano/06-solid-basico)

**Reto del jefe, El Linter Implacable:** PR revisado con CI verde.

[Ver el código](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/02-artesano) · Insignia: **Artesano**

</details>

<details>
<summary><b>03 · Bosque Hexagonal</b> (Puertos y adaptadores)</summary>

Aprende a estructurar un proyecto de agentes con puertos y adaptadores, para cambiar de modelo o de tool sin reescribir tu lógica.

- [¿Por qué necesitamos arquitectura?](https://workshop-agent.cajaturbo.com/region/03-bosque-hexagonal/01-por-que-arquitectura)
- [Capas: dominio, aplicación e infraestructura](https://workshop-agent.cajaturbo.com/region/03-bosque-hexagonal/02-capas)
- [Puertos y adaptadores](https://workshop-agent.cajaturbo.com/region/03-bosque-hexagonal/03-puertos-y-adaptadores)
- [Inyección de dependencias sin framework](https://workshop-agent.cajaturbo.com/region/03-bosque-hexagonal/04-inyeccion-de-dependencias)
- [Estructura base de un proyecto de agentes](https://workshop-agent.cajaturbo.com/region/03-bosque-hexagonal/05-estructura-base)

**Reto del jefe, El Gólem Acoplado:** Construye un esqueleto hexagonal con un LLM simulado (fake adapter) y tests que pasen sin conexión a Azure.

[Ver el código](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/03-hexagonal) · Insignia: **Arquitecto**

</details>

<details>
<summary><b>04 · Forja del Primer Agente</b> (Agent Framework + Foundry)</summary>

Crea tu primer agente con Microsoft Agent Framework sobre Azure AI Foundry: proyecto, despliegue de modelo, instrucciones, ejecución y streaming.

- [Tu proyecto en Azure AI Foundry](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente/01-proyecto-en-azure-ai-foundry)
- [Desplegar un modelo](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente/02-desplegar-un-modelo)
- [Tu primer agente](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente/03-tu-primer-agente)
- [Instrucciones](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente/04-instrucciones)
- [Streaming](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente/05-streaming)
- [Sesiones: la memoria de la conversación](https://workshop-agent.cajaturbo.com/region/04-forja-del-primer-agente/06-threads)

**Reto del jefe, El Herrero de Prompts:** Agente tutor que responde en streaming.

[Ver el código](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/04-primer-agente) · Insignia: **Forjador**

</details>

<details>
<summary><b>05 · Armería de Tools</b> (Function tools y MCP)</summary>

Dale herramientas a tu agente: function tools, tools alojadas, servidores MCP y aprobación humana antes de ejecutar.

- [Function tools](https://workshop-agent.cajaturbo.com/region/05-armeria-de-tools/01-function-tools)
- [Tools alojadas en Foundry](https://workshop-agent.cajaturbo.com/region/05-armeria-de-tools/02-tools-alojadas)
- [Servidores MCP](https://workshop-agent.cajaturbo.com/region/05-armeria-de-tools/03-servidores-mcp)
- [Aprobación humana de tools](https://workshop-agent.cajaturbo.com/region/05-armeria-de-tools/04-aprobacion-humana-de-tools)

**Reto del jefe, El Mimic de las Tools:** Agente con 3 tools propias.

[Ver el código](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/05-tools) · Insignia: **Armero**

</details>

<details>
<summary><b>06 · Biblioteca de la Memoria</b> (Threads y RAG)</summary>

Haz que tu agente recuerde: threads persistentes, context providers y RAG con Azure AI Search.

- [Conversaciones persistentes](https://workshop-agent.cajaturbo.com/region/06-biblioteca-de-la-memoria/01-threads-persistentes)
- [Context providers](https://workshop-agent.cajaturbo.com/region/06-biblioteca-de-la-memoria/02-context-providers)
- [RAG con Azure AI Search](https://workshop-agent.cajaturbo.com/region/06-biblioteca-de-la-memoria/03-rag-con-azure-ai-search)

**Reto del jefe, El Bibliotecario Olvidadizo:** Agente que responde sobre tus documentos.

[Ver el código](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/06-memoria) · Insignia: **Bibliotecario**

</details>

<details>
<summary><b>07 · Consejo Multiagente</b> (Workflows)</summary>

Coordina varios agentes con workflows: secuencial, concurrente, handoff, group chat y checkpoints.

- [Workflows secuenciales](https://workshop-agent.cajaturbo.com/region/07-consejo-multiagente/01-workflows-secuenciales)
- [Concurrencia](https://workshop-agent.cajaturbo.com/region/07-consejo-multiagente/02-concurrencia)
- [Handoff](https://workshop-agent.cajaturbo.com/region/07-consejo-multiagente/03-handoff)
- [Group chat](https://workshop-agent.cajaturbo.com/region/07-consejo-multiagente/04-group-chat)
- [Checkpoints](https://workshop-agent.cajaturbo.com/region/07-consejo-multiagente/05-checkpoints)

**Reto del jefe, El Consejo Discordante:** Equipo de 3 agentes coordinados.

[Ver el código](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/07-multiagente) · Insignia: **Estratega**

</details>

<details>
<summary><b>08 · Muralla de Guardrails</b> (Content Safety, Prompt Shields)</summary>

Protege tu agente con Azure AI Content Safety, Prompt Shields, middleware de agentes, validación de salidas y human-in-the-loop.

- [Azure AI Content Safety](https://workshop-agent.cajaturbo.com/region/08-muralla-de-guardrails/01-azure-ai-content-safety)
- [Prompt Shields](https://workshop-agent.cajaturbo.com/region/08-muralla-de-guardrails/02-prompt-shields)
- [Middleware de agentes](https://workshop-agent.cajaturbo.com/region/08-muralla-de-guardrails/03-middleware-de-agentes)
- [Validación de salidas](https://workshop-agent.cajaturbo.com/region/08-muralla-de-guardrails/04-validacion-de-salidas)
- [Human-in-the-loop](https://workshop-agent.cajaturbo.com/region/08-muralla-de-guardrails/05-human-in-the-loop)

**Reto del jefe, El Jailbreaker:** Agente que bloquea jailbreaks y datos sensibles.

[Ver el código](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/08-guardrails) · Insignia: **Guardián**

</details>

<details>
<summary><b>09 · Torre de Observabilidad</b> (OpenTelemetry y tracing)</summary>

Observa lo que hace tu agente: OpenTelemetry en Agent Framework, tracing en Foundry, Application Insights y logs estructurados.

- [OpenTelemetry en Agent Framework](https://workshop-agent.cajaturbo.com/region/09-torre-de-observabilidad/01-opentelemetry-en-agent-framework)
- [Spans propios y árbol de trazas](https://workshop-agent.cajaturbo.com/region/09-torre-de-observabilidad/02-tracing-en-foundry)
- [Application Insights y métricas](https://workshop-agent.cajaturbo.com/region/09-torre-de-observabilidad/03-application-insights)
- [Logs estructurados](https://workshop-agent.cajaturbo.com/region/09-torre-de-observabilidad/04-logs-estructurados)

**Reto del jefe, El Espectro sin Trazas:** Traza completa de una conversación.

[Ver el código](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/09-observabilidad) · Insignia: **Vigía**

</details>

<details>
<summary><b>10 · Ciudadela de Monitoreo</b> (Evaluaciones y alertas)</summary>

Mide la calidad y el costo de tu agente con evaluaciones, dashboards y alertas, y califícalo con un juez local en Foundry Local.

- [Evaluaciones con Azure AI Evaluation SDK](https://workshop-agent.cajaturbo.com/region/10-ciudadela-de-monitoreo/01-evaluaciones-con-azure-ai-evaluation-sdk)
- [Métricas de calidad y costo](https://workshop-agent.cajaturbo.com/region/10-ciudadela-de-monitoreo/02-metricas-de-calidad-y-costo)
- [Dashboards](https://workshop-agent.cajaturbo.com/region/10-ciudadela-de-monitoreo/03-dashboards)
- [Alertas](https://workshop-agent.cajaturbo.com/region/10-ciudadela-de-monitoreo/04-alertas)
- [Juez local con Foundry Local](https://workshop-agent.cajaturbo.com/region/10-ciudadela-de-monitoreo/05-juez-local-con-foundry-local)

**Reto del jefe, El Oráculo de Métricas:** Dashboard con alerta de calidad.

[Ver el código](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/10-evaluacion) · Insignia: **Centinela**

</details>

<details>
<summary><b>11 · Jefe Final</b> (Proyecto integrador)</summary>

Lleva un agente a producción de punta a punta: guardrails, trazas, monitoreo y despliegue.

- [Diseño del proyecto](https://workshop-agent.cajaturbo.com/region/11-jefe-final/01-diseno-del-proyecto)
- [Implementación](https://workshop-agent.cajaturbo.com/region/11-jefe-final/02-implementacion)
- [Despliegue](https://workshop-agent.cajaturbo.com/region/11-jefe-final/03-despliegue)

**Reto del jefe, El Arquitecto Caído:** Agente en producción con guardrails, trazas y monitoreo.

[Ver el código](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/tree/11-proyecto-final) · Insignia: **Leyenda**

</details>

## ❓ Preguntas frecuentes

**¿Cuánto cuesta?** El curso es gratis. Desde el módulo 04, conversar con el agente real requiere una suscripción de Azure y el uso de los modelos puede generar cargos en tu cuenta. El código de los módulos 00 al 03 y los tests de todos los módulos funcionan sin Azure.

**¿Necesito saber Python?** No. Los módulos 00 y 01 preparan tu equipo y cubren los fundamentos.

**¿Puedo empezar por la mitad?** El código, sí: parte de la rama del módulo anterior al que quieres hacer. En la plataforma, las regiones se recorren en orden.

**¿Puedo mostrar mi avance?** Sí. Cada insignia que ganas tiene una página pública que puedes compartir en LinkedIn y otras redes.

**¿Encontraste un error?** [Abre un issue](https://github.com/jesteban19/crea-tu-primer-agente-de-ia/issues) y cuéntame en qué módulo estás.

## 👋 Quién está detrás

Soy **Joseph Esteban**, desarrollador full-stack y de IA. Trabajo con Azure AI, Semantic Kernel, Python, C#, Java y Node.js, y comparto en español lo que aprendo construyendo agentes.

Creé este curso para que tu primer agente no se quede en una demo.

[LinkedIn](https://www.linkedin.com/in/josephesteban/) · [YouTube](https://www.youtube.com/c/JosephEstebanCarrasco) · [TikTok](https://www.tiktok.com/@josephestebandev) · [josephesteban.com](https://josephesteban.com/) · [GitHub](https://github.com/jesteban19)

**¿Quieres más práctica?** Mira mi curso [Crea tu agente desde cero con MAF](https://github.com/jesteban19/curso-crea-tu-agente-desde-cero-con-maf), con clases en YouTube.

---

<div align="center">

### Tu primer agente empieza con una carpeta vacía.

## [🚀 Entrar al curso gratis](https://workshop-agent.cajaturbo.com)

</div>
