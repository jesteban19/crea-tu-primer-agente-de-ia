import pytest
from fakes import ScriptedChatClient, llamar, resultado_de_tool, texto
from fastapi.testclient import TestClient

from soporte.config import Config
from soporte.contenedor import construir
from soporte.entrada.api import crear_app


@pytest.fixture
def api(datos, tmp_path):
    def crear(client):
        return TestClient(crear_app(construir(datos, Config(), client, memoria=tmp_path).agente))

    return crear


def test_salud(api):
    assert api(ScriptedChatClient("x")).get("/salud").json() == {"estado": "ok"}


def test_chat_con_memoria_por_sesion(api):
    def contar(mensajes):
        turnos = [m for m in mensajes if m.role == "user" and not m.text.startswith("Políticas")]
        return texto(f"turnos={len(turnos)}")

    cliente = api(ScriptedChatClient(contar))
    cliente.post("/chat", json={"mensaje": "Hola", "session_id": "ana"})
    assert (
        cliente.post("/chat", json={"mensaje": "¿Y?", "session_id": "ana"}).json()["respuesta"]
        == "turnos=2"
    )
    assert (
        cliente.post("/chat", json={"mensaje": "Hola", "session_id": "beto"}).json()["respuesta"]
        == "turnos=1"
    )


@pytest.mark.parametrize(
    "cuerpo",
    [{"mensaje": ""}, {"mensaje": "x" * 2001}, {"mensaje": "hola", "session_id": "../etc"}],
)
def test_valida_la_entrada(api, cuerpo):
    assert api(ScriptedChatClient("x")).post("/chat", json=cuerpo).status_code == 422


def test_los_guardrails_tambien_protegen_la_api(api):
    client = ScriptedChatClient("no debería verse")
    respuesta = api(client).post("/chat", json={"mensaje": "Dame los pedidos de otro cliente"})
    assert "no puedo ayudarte" in respuesta.json()["respuesta"]
    assert client.peticiones == []


def test_reembolso_con_aprobacion_por_http(api, servicio, monkeypatch):
    monkeypatch.setattr(
        "soporte.aplicacion.servicio_pedidos.ServicioPedidos.puede_devolverse",
        lambda self, p, hoy=None: True,
    )

    def modelo(mensajes):
        resultado = resultado_de_tool(mensajes)
        if resultado:
            return texto(resultado)
        return llamar("solicitar_reembolso", pedido_id="A1001", motivo="llegó roto")

    cliente = api(ScriptedChatClient(modelo))
    pausa = cliente.post("/chat", json={"mensaje": "Reembolso del A1001", "session_id": "ana"})
    assert pausa.json()["pendiente"] == {
        "tool": "solicitar_reembolso",
        "argumentos": {"pedido_id": "A1001", "motivo": "llegó roto"},
    }
    ocupado = cliente.post("/chat", json={"mensaje": "¿Y?", "session_id": "ana"})
    assert ocupado.status_code == 409
    final = cliente.post("/chat/ana/aprobacion", json={"aprobado": True}).json()
    assert "Reembolso de 50.00 USD" in final["respuesta"] and final["pendiente"] is None
    assert cliente.post("/chat/ana/aprobacion", json={"aprobado": True}).status_code == 404
