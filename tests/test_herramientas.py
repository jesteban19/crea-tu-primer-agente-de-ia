from datetime import date
from pathlib import Path

import pytest
from fakes import ScriptedChatClient, llamar, resultado_de_tool, texto

from soporte.adaptadores.mcp_cliente import conectar_catalogo
from soporte.aplicacion.agente import crear_agente
from soporte.aplicacion.aprobaciones import resolver_aprobaciones
from soporte.aplicacion.herramientas import crear_herramientas
from soporte.entrada.chat import conversar


@pytest.fixture
def herramientas(servicio):
    return {t.name: t for t in crear_herramientas(servicio)}


def modelo_que_usa(tool, **argumentos):
    """El 'modelo' pide la tool y luego responde con su resultado."""

    def responder(mensajes):
        resultado = resultado_de_tool(mensajes)
        return texto(f"Listo: {resultado}") if resultado else llamar(tool, **argumentos)

    return ScriptedChatClient(responder)


def test_las_tools_son_funciones_normales(herramientas):
    assert "enviado" in herramientas["consultar_pedido"].func("A1002")
    assert "No existe el pedido A0000" in herramientas["consultar_pedido"].func("A0000")
    assert herramientas["pedidos_del_cliente"].func("ana@correo.com").startswith("A1003")


def test_el_esquema_que_ve_el_modelo(herramientas):
    esquema = herramientas["solicitar_reembolso"].to_json_schema_spec()["function"]
    assert "aprobación" in esquema["description"]
    assert esquema["parameters"]["properties"]["motivo"]["maxLength"] == 200
    assert herramientas["solicitar_reembolso"].approval_mode == "always_require"
    assert herramientas["consultar_pedido"].approval_mode != "always_require"


async def test_el_agente_consulta_un_pedido(servicio):
    client = modelo_que_usa("consultar_pedido", pedido_id="A1002")
    agente = crear_agente(client, herramientas=crear_herramientas(servicio))
    assert "A1002: enviado" in (await agente.run("¿Cómo va mi pedido A1002?")).text


async def test_el_reembolso_espera_aprobacion(servicio, monkeypatch):
    monkeypatch.setattr(servicio, "puede_devolverse", lambda p, hoy=None: True)
    client = modelo_que_usa("solicitar_reembolso", pedido_id="A1001", motivo="llegó roto")
    agente = crear_agente(client, herramientas=crear_herramientas(servicio))
    session = agente.create_session()
    respuesta = await agente.run("Quiero mi dinero de vuelta del A1001", session=session)
    assert respuesta.user_input_requests and servicio.reembolsos == []

    rechazado = await resolver_aprobaciones(agente, respuesta, session, lambda n, a: False)
    assert servicio.reembolsos == [] and rechazado.text

    respuesta = await agente.run("Insisto", session=session)
    vistos = []
    final = await resolver_aprobaciones(
        agente, respuesta, session, lambda n, a: vistos.append(a) or True
    )
    assert vistos == [{"pedido_id": "A1001", "motivo": "llegó roto"}]
    assert servicio.reembolsos == [("A1001", "llegó roto")]
    assert "Reembolso de 50.00 USD" in final.text


def test_la_politica_tambien_protege_el_reembolso(servicio):
    assert "no cumple la política" in servicio.solicitar_reembolso("A1004", "x", date(2026, 12, 16))


async def test_el_chat_pide_aprobacion_en_la_terminal(servicio, monkeypatch):
    monkeypatch.setattr(servicio, "puede_devolverse", lambda p, hoy=None: True)
    agente = crear_agente(
        modelo_que_usa("solicitar_reembolso", pedido_id="A1001", motivo="no funciona"),
        herramientas=crear_herramientas(servicio),
    )
    entradas = iter(["Reembolso del A1001", "s", "salir"])
    salida: list[str] = []
    await conversar(
        agente,
        lambda _: next(entradas),
        lambda *p, end="\n", flush=False: salida.append("".join(map(str, p)) + end),
    )
    assert servicio.reembolsos == [("A1001", "no funciona")]
    assert "Reembolso de 50.00 USD" in "".join(salida)


async def test_tools_del_servidor_mcp():
    raiz = Path(__file__).parents[1]
    agente = crear_agente(modelo_que_usa("buscar_producto", nombre="Funda"))
    async with conectar_catalogo(raiz) as catalogo:
        assert [f.name for f in catalogo.functions] == ["buscar_producto"]
        respuesta = await agente.run("¿Tienen fundas?", tools=catalogo)
    assert "15.50 USD, 40 unidades" in respuesta.text
