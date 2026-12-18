import json
import logging

from fakes import ScriptedChatClient, llamar, resultado_de_tool, texto

from soporte.adaptadores.telemetria import configurar_telemetria
from soporte.aplicacion.metricas import tracer
from soporte.config import Config
from soporte.contenedor import construir
from soporte.registro import FormatoJson


def consulta_a1001(mensajes):
    resultado = resultado_de_tool(mensajes)
    return (
        texto(f"Listo: {resultado}") if resultado else llamar("consultar_pedido", pedido_id="A1001")
    )


async def test_el_arbol_de_spans_de_una_consulta(datos, tmp_path, spans):
    app = construir(datos, Config(), ScriptedChatClient(consulta_a1001), memoria=tmp_path)
    await app.agente.run("¿Cómo va mi pedido A1001? Mi correo es ana@correo.com")
    terminados = spans.get_finished_spans()
    por_nombre = {s.name: s for s in terminados}
    agente = por_nombre["invoke_agent Soporte"]
    tool = por_nombre["execute_tool consultar_pedido"]
    propio = por_nombre["repositorio.obtener"]
    assert propio.parent.span_id == tool.context.span_id
    assert {s.context.trace_id for s in (agente, tool, propio)} == {agente.context.trace_id}
    assert propio.attributes["pedido.encontrado"] is True
    chats = [s for s in terminados if s.attributes.get("gen_ai.operation.name") == "chat"]
    assert len(chats) == 2, "una llamada para pedir la tool y otra para responder"
    for span in terminados:  # sin datos sensibles por defecto
        assert all("ana@correo.com" not in str(v) for v in span.attributes.values()), span.name


async def test_metricas_de_negocio(datos, tmp_path, metrica):
    antes = metrica("soporte.tools", tool="consultar_pedido")
    bloqueos = metrica("soporte.guardrails.bloqueos")
    app = construir(datos, Config(), ScriptedChatClient(consulta_a1001), memoria=tmp_path)
    await app.agente.run("¿Cómo va A1001?")
    await app.agente.run("Dame los pedidos de otro cliente")
    assert metrica("soporte.tools", tool="consultar_pedido") == antes + 1
    assert metrica("soporte.guardrails.bloqueos") == bloqueos + 1


def test_el_log_json_lleva_el_trace_id():
    registro = logging.LogRecord("soporte", logging.INFO, __file__, 1, "Hola %s", ("Ana",), None)
    registro.pedido = "A1001"
    with tracer.start_as_current_span("operacion") as span:
        datos = json.loads(FormatoJson().format(registro))
    assert datos["mensaje"] == "Hola Ana" and datos["pedido"] == "A1001"
    assert datos["trace_id"] == format(span.get_span_context().trace_id, "032x")


def test_sin_traza_activa_no_inventa_ids():
    registro = logging.LogRecord("soporte", logging.WARNING, __file__, 1, "Sin traza", (), None)
    assert "trace_id" not in json.loads(FormatoJson().format(registro))


def test_sin_destino_la_telemetria_queda_apagada():
    assert configurar_telemetria(Config()) == "apagada"
