from agent_framework import Message
from fakes import ScriptedChatClient, texto

from soporte.aplicacion.agente import crear_agente, preguntar, preguntar_en_streaming
from soporte.entrada.chat import conversar


async def test_envia_las_instrucciones_y_devuelve_texto():
    client = ScriptedChatClient("Los envíos tardan de 3 a 5 días hábiles.")
    agente = crear_agente(client, "Retro Store")
    assert (
        await preguntar(agente, "¿Cuánto tarda un envío?")
        == "Los envíos tardan de 3 a 5 días hábiles."
    )
    instrucciones = client.opciones[-1]["instructions"]
    assert "asistente de soporte de Retro Store" in instrucciones
    assert "Nunca inventas datos" in instrucciones
    assert client.peticiones[-1][-1].text == "¿Cuánto tarda un envío?"


async def test_streaming_entrega_trozos_en_orden():
    agente = crear_agente(ScriptedChatClient("Puedes devolverlo hasta 30 días después"))
    trozos = [t async for t in preguntar_en_streaming(agente, "¿Puedo devolverlo?")]
    assert len(trozos) > 1
    assert "".join(trozos) == "Puedes devolverlo hasta 30 días después"


async def test_la_sesion_recuerda_la_conversacion():
    def responder(mensajes: list[Message]) -> Message:
        return texto(f"turnos={sum(m.role == 'user' for m in mensajes)}")

    agente = crear_agente(ScriptedChatClient(responder))
    session = agente.create_session()
    await preguntar(agente, "Hola", session)
    assert await preguntar(agente, "¿Recuerdas?", session) == "turnos=2"
    assert await preguntar(agente, "Sin sesión") == "turnos=1"


async def test_chat_en_la_terminal():
    entradas = iter(["¿Hacen envíos?", "", "salir"])
    salida: list[str] = []

    def escribir(*partes, end="\n", flush=False):
        salida.append("".join(map(str, partes)) + end)

    await conversar(
        crear_agente(ScriptedChatClient("Sí, a todo el país.")), lambda _: next(entradas), escribir
    )
    assert "Soporte: Sí, a todo el país." in "".join(salida)
