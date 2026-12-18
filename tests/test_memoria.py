from pathlib import Path

from agent_framework import Agent
from fakes import ScriptedChatClient, texto

from soporte.adaptadores.conocimiento_local import ConocimientoEnArchivos
from soporte.aplicacion.memoria import PerfilClienteProvider
from soporte.config import Config
from soporte.contenedor import construir

RAIZ = Path(__file__).parents[1]


def contar_turnos(mensajes):
    return texto(
        f"turnos={sum(m.role == 'user' and not m.text.startswith('Políticas') for m in mensajes)}"
    )


async def test_el_historial_sobrevive_a_un_reinicio(datos, tmp_path):
    app = construir(datos, Config(), ScriptedChatClient(contar_turnos), memoria=tmp_path)
    session = app.agente.create_session(session_id="cliente-ana")
    await app.agente.run("Hola", session=session)
    await app.agente.run("¿Sigues ahí?", session=session)

    # "Reiniciamos": otro contenedor, otro cliente, misma carpeta y mismo session_id.
    client = ScriptedChatClient(contar_turnos)
    otra = construir(datos, Config(), client, memoria=tmp_path)
    respuesta = await otra.agente.run(
        "¿Me recuerdas?", session=otra.agente.create_session(session_id="cliente-ana")
    )
    assert respuesta.text == "turnos=3"
    assert any(tmp_path.iterdir())


async def test_el_perfil_del_cliente_se_aprende():
    client = ScriptedChatClient("Entendido.")
    agente = Agent(
        client=client, name="s", instructions="Base.", context_providers=[PerfilClienteProvider()]
    )
    session = agente.create_session()
    await agente.run("Hola, me llamo lucía y mi correo es Lucia@Correo.com", session=session)
    await agente.run("¿Qué pedidos tengo?", session=session)
    instrucciones = client.opciones[-1]["instructions"]
    assert "correo: lucia@correo.com" in instrucciones and "nombre: Lucía" in instrucciones


def test_el_recuperador_encuentra_la_politica_correcta():
    conocimiento = ConocimientoEnArchivos(RAIZ / "conocimiento")
    assert (
        conocimiento.buscar("¿Cuántos días tengo para una devolución?")[0].fuente
        == "devoluciones.md"
    )
    assert conocimiento.buscar("¿El envío es gratis?")[0].fuente == "envios.md"
    assert conocimiento.buscar("dragones voladores") == []


async def test_el_agente_recibe_las_politicas_y_debe_citarlas(datos, tmp_path):
    client = ScriptedChatClient("Tienes 12 meses [garantia.md].")
    app = construir(datos, Config(), client, conocimiento=RAIZ / "conocimiento", memoria=tmp_path)
    await app.agente.run("¿Cuánta garantía tiene una consola?", session=app.agente.create_session())
    enviados = " ".join(m.text or "" for m in client.peticiones[-1])
    assert "[garantia.md] # Garantía" in enviados
    assert "cita su archivo" in client.opciones[-1]["instructions"]
