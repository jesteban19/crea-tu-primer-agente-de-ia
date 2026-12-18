"""Entrada: el comando `soporte` traduce la terminal a casos de uso."""

import argparse
import asyncio
import logging
from pathlib import Path

from ..adaptadores.mcp_cliente import conectar_catalogo
from ..adaptadores.notificador_consola import notificar_por_consola
from ..adaptadores.reportes import EXPORTADORES, generar_reporte
from ..adaptadores.repositorio_json import RepositorioJson
from ..adaptadores.telemetria import configurar_telemetria
from ..aplicacion.agente import preguntar
from ..aplicacion.avisos import avisar_a_todos
from ..aplicacion.servicio_pedidos import ServicioPedidos
from ..config import ConfigError, cargar_config
from ..contenedor import construir
from ..dominio.errores import SoporteError
from ..registro import configurar_logging
from .chat import conversar

log = logging.getLogger("soporte")
DATOS = Path("datos/pedidos.json")


def saludo(tienda: str) -> str:
    return f"Hola, soy el asistente de soporte de {tienda}. ¿En qué te ayudo?"


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="soporte")
    sub = parser.add_subparsers(dest="comando")
    pedido = sub.add_parser("pedido", help="Muestra un pedido")
    pedido.add_argument("id")
    cliente = sub.add_parser("cliente", help="Pedidos de un cliente")
    cliente.add_argument("correo")
    sub.add_parser("avisar", help="Avisa a los clientes con pedidos enviados")
    reporte = sub.add_parser("reporte", help="Exporta todos los pedidos")
    reporte.add_argument("--formato", choices=sorted(EXPORTADORES), default="csv")
    consulta = sub.add_parser("preguntar", help="Una pregunta al agente")
    consulta.add_argument("pregunta")
    chat = sub.add_parser("chat", help="Conversa con el agente")
    chat.add_argument("--cliente", help="Tu correo: retoma tu conversación anterior")
    equipo = sub.add_parser("equipo", help="El triaje deriva tu consulta a un especialista")
    equipo.add_argument("consulta")
    reclamo = sub.add_parser("reclamo", help="Logística, finanzas y legal analizan un reclamo")
    reclamo.add_argument("texto")
    evaluar = sub.add_parser("evaluar", help="Evalúa el agente con el conjunto dorado")
    evaluar.add_argument("--golden", type=Path, default=Path("evals/golden.jsonl"))
    evaluar.add_argument(
        "--juez", choices=["ninguno", "foundry-local", "decision"], default="ninguno"
    )
    evaluar.add_argument("--modelo-juez", default="qwen2.5-0.5b", help="Alias en Foundry Local")
    return parser


async def chat_con_catalogo(agente, cliente: str | None = None) -> None:
    # El servidor MCP vive mientras dura el chat; sus tools se suman a las del agente.
    async with conectar_catalogo() as catalogo:
        await conversar(agente, tools=catalogo, cliente=cliente)


def ejecutar_evaluacion(args, agente, juez=None) -> int:
    """Corre la evaluación, escribe reportes/ y sale con 1 si hay alertas."""
    from contextlib import ExitStack

    from ..evaluacion.alertas import codigo_de_salida, revisar
    from ..evaluacion.dashboard import tabla_markdown
    from ..evaluacion.dataset import cargar, guardar_resultados
    from ..evaluacion.evaluar import evaluar

    with ExitStack() as pila:
        if juez is None and args.juez == "foundry-local":
            from ..adaptadores.foundry_local import config_juez_chat
            from ..evaluacion.juez import JuezEvaluacionAzure

            juez = JuezEvaluacionAzure(config_juez_chat(args.modelo_juez))
        elif juez is None and args.juez == "decision":
            from ..adaptadores.foundry_local import sesion_de_decision
            from ..evaluacion.juez import JuezDecision

            juez = JuezDecision(pila.enter_context(sesion_de_decision(args.modelo_juez)))
        filas, resumen = asyncio.run(evaluar(agente, cargar(args.golden), juez=juez))
    guardar_resultados(Path("reportes/resultados.jsonl"), filas)
    reporte = tabla_markdown(resumen, filas)
    Path("reportes/evaluacion.md").write_text(reporte, encoding="utf-8")
    print(reporte)
    alertas = revisar(resumen)
    for alerta in alertas:
        print(f"ALERTA: {alerta}")
    return codigo_de_salida(alertas)


async def ejecutar_equipo(args, config, client, servicio) -> str:
    from ..aplicacion.equipo.reclamos import analizar_reclamo, crear_analisis
    from ..aplicacion.equipo.triaje import atender, crear_mesa_de_ayuda

    if client is None:
        from ..adaptadores.foundry import crear_cliente_foundry

        client = crear_cliente_foundry(config)

    def fabrica(_nombre: str):
        # El chat client no guarda estado: todos los agentes pueden compartirlo.
        return client

    if args.comando == "equipo":
        autor, respuesta = await atender(crear_mesa_de_ayuda(fabrica, servicio), args.consulta)
        return f"[{autor}] {respuesta}"
    opiniones = await analizar_reclamo(crear_analisis(fabrica), args.texto)
    return "\n".join(f"[{quien}] {texto}" for quien, texto in opiniones.items())


def main(argv: list[str] | None = None, datos: Path = DATOS, client=None) -> int:
    args = construir_parser().parse_args(argv)
    config = cargar_config()
    configurar_logging(config.log_level, config.log_json)
    servicio = ServicioPedidos(RepositorioJson(datos))
    try:
        if args.comando == "pedido":
            p = servicio.buscar(args.id)
            print(f"{p.id} · {p.estado} · {p.total:.2f} USD · {p.fecha}")
        elif args.comando == "cliente":
            for p in servicio.de_cliente(args.correo):
                print(f"{p.id} · {p.estado} · {p.total:.2f} USD")
        elif args.comando == "avisar":
            enviados = [p for p in servicio.repo.listar() if p.estado == "enviado"]
            for linea in asyncio.run(avisar_a_todos(enviados, notificar_por_consola)):
                print(linea)
        elif args.comando == "reporte":
            print(generar_reporte(servicio.repo.listar(), EXPORTADORES[args.formato]))
        elif args.comando in {"preguntar", "chat"}:
            configurar_telemetria(config)
            agente = construir(datos, config, client).agente
            if args.comando == "chat":
                asyncio.run(chat_con_catalogo(agente, args.cliente))
            else:
                print(asyncio.run(preguntar(agente, args.pregunta)))
        elif args.comando == "evaluar":
            return ejecutar_evaluacion(args, construir(datos, config, client).agente)
        elif args.comando in {"equipo", "reclamo"}:
            print(asyncio.run(ejecutar_equipo(args, config, client, servicio)))
        else:
            print(saludo(config.nombre_tienda))
    except ConfigError as e:
        print(e)
        return 2
    except SoporteError as e:
        log.warning("Comando fallido: %s", e)
        print(f"Error: {e}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
