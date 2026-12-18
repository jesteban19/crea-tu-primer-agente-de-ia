from fakes import ScriptedChatClient, llamar, resultado_de_tool, texto

from soporte.aplicacion.equipo.comite import crear_comite, deliberar
from soporte.aplicacion.equipo.reclamos import analizar_reclamo, crear_analisis
from soporte.aplicacion.equipo.redaccion import crear_redaccion, redactar_correo
from soporte.aplicacion.equipo.triaje import atender, crear_mesa_de_ayuda
from soporte.entrada.cli import main


def fabrica_eco(nombre: str) -> ScriptedChatClient:
    """Cada agente responde '<nombre>(<lo último que recibió>)' para ver el recorrido."""
    return ScriptedChatClient(lambda m: texto(f"{nombre}({m[-1].text})"))


async def test_handoff_deriva_y_el_especialista_usa_sus_tools(servicio):
    def fabrica(nombre: str) -> ScriptedChatClient:
        if nombre == "triaje":
            return ScriptedChatClient(
                lambda m: (
                    texto("Te paso con pedidos.")
                    if resultado_de_tool(m)
                    else llamar("handoff_to_pedidos")
                )
            )

        def pedidos(m):
            resultado = resultado_de_tool(m)
            return texto(resultado) if resultado else llamar("consultar_pedido", pedido_id="A1002")

        return ScriptedChatClient(pedidos)

    autor, respuesta = await atender(crear_mesa_de_ayuda(fabrica, servicio), "¿Dónde está A1002?")
    assert autor == "pedidos"
    assert "A1002: enviado" in respuesta


async def test_redaccion_secuencial_con_checkpoints(tmp_path):
    workflow = crear_redaccion(fabrica_eco, checkpoints=tmp_path)
    assert (
        await redactar_correo(workflow, "reembolso A1001") == "revisor(redactor(reembolso A1001))"
    )
    assert any(tmp_path.iterdir()), "se guardó al menos un checkpoint"


async def test_analisis_concurrente_reune_a_los_tres_expertos():
    opiniones = await analizar_reclamo(crear_analisis(fabrica_eco), "Llegó la caja vacía")
    assert set(opiniones) == {"logistica", "finanzas", "legal"}
    assert opiniones["legal"] == "legal(Llegó la caja vacía)"


async def test_el_comite_alterna_turnos():
    comite = crear_comite(lambda n: ScriptedChatClient(f"Opina {n}"), rondas=4)
    turnos = await deliberar(comite, "¿Reembolsamos el A1004 fuera de plazo?")
    assert [quien for quien, _ in turnos] == ["defensor", "auditor", "defensor", "auditor"]


def test_cli_reclamo(capsys, datos):
    assert main(["reclamo", "Llegó roto"], datos, ScriptedChatClient("Revisado.")) == 0
    salida = capsys.readouterr().out
    assert "[logistica] Revisado." in salida and "[legal] Revisado." in salida
