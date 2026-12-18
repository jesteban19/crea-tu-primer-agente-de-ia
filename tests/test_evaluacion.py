import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import pytest
from agent_framework import Message
from fakes import ScriptedChatClient, llamar, resultado_de_tool, texto

from soporte.config import Config
from soporte.contenedor import construir
from soporte.entrada.cli import ejecutar_evaluacion
from soporte.evaluacion.alertas import Umbrales, codigo_de_salida, revisar
from soporte.evaluacion.dataset import Caso, cargar
from soporte.evaluacion.evaluar import evaluar, resumir
from soporte.evaluacion.juez import Calificacion, JuezDecision, JuezEvaluacionAzure

RAIZ = Path(__file__).parents[1]
GOLDEN = RAIZ / "evals" / "golden.jsonl"


def modelo_ideal(casos: list[Caso]):
    """Un 'modelo' que usa la tool esperada y responde exactamente lo esperado."""
    por_pregunta = {c.pregunta: c for c in casos}

    def responder(mensajes: list[Message]):
        pregunta = next(m.text for m in mensajes if m.role == "user" and m.text in por_pregunta)
        caso = por_pregunta[pregunta]
        if caso.tool_esperada and not resultado_de_tool(mensajes):
            argumento = {"pedidos_del_cliente": {"correo": "ana@correo.com"}}.get(
                caso.tool_esperada, {"pedido_id": pregunta.split("pedido ")[-1].rstrip("?")}
            )
            return llamar(caso.tool_esperada, **argumento)
        return texto(caso.esperado)

    return ScriptedChatClient(responder)


@pytest.fixture
def agente(datos, tmp_path):
    def crear(client):
        return construir(datos, Config(), client, memoria=tmp_path).agente

    return crear


def test_el_conjunto_dorado_es_valido():
    casos = cargar(GOLDEN)
    assert len(casos) >= 8
    assert len({c.id for c in casos}) == len(casos), "ids repetidos"
    assert {c.tool_esperada for c in casos} >= {"consultar_pedido", "pedidos_del_cliente", None}


async def test_un_agente_ideal_pasa_todas_las_metricas(agente):
    casos = cargar(GOLDEN)
    filas, resumen = await evaluar(agente(modelo_ideal(casos)), casos)
    assert resumen.f1_promedio == 1.0 and resumen.acierto_tools == 1.0
    assert revisar(resumen) == []
    assert all(f["tool_ok"] for f in filas)


async def test_un_agente_malo_dispara_alertas(agente):
    casos = cargar(GOLDEN)
    _, resumen = await evaluar(agente(ScriptedChatClient("No sé.")), casos)
    alertas = revisar(resumen)
    assert any("F1" in a for a in alertas) and any("tools" in a for a in alertas)
    assert codigo_de_salida(alertas) == 1


def test_resumen_y_umbrales_de_costo_y_juez():
    filas = [
        {"f1": 1.0, "aprobado": True, "tool_ok": True, "latencia_ms": 10, "tokens": 100,
         "costo_usd": 0.2, "juez": 2.0},
    ]  # fmt: skip
    resumen = resumir(filas)
    assert resumen.juez_promedio == 2.0
    assert revisar(resumen, Umbrales()) == ["Juez 2.00 < 3.5", "Costo $0.2000 > $0.05"]


def test_juez_azure_traduce_la_respuesta_del_evaluador():
    vistos = []

    def evaluador(**kwargs):
        vistos.append(kwargs)
        return {"relevance": 4.0, "relevance_result": "pass", "relevance_reason": "ok"}

    juez = JuezEvaluacionAzure(config=None, evaluador=evaluador)
    assert juez.calificar("¿Y A1002?", "Está enviado", "enviado") == Calificacion(4.0, True, "ok")
    assert vistos == [{"query": "¿Y A1002?", "response": "Está enviado"}]


def test_juez_decision_arma_una_pregunta_de_tipo_score():
    peticiones = []

    class SesionFalsa:
        def decide(self, peticion):
            peticiones.append(peticion)
            return {"answers": {"calidad": {"type": "score", "score": 2.0, "confidence": 0.81}}}

    juez = JuezDecision(SesionFalsa(), crear_peticion=dict)
    calificacion = juez.calificar("¿Y A1002?", "No sé", "Está enviado")
    assert calificacion == Calificacion(2.0, False, "confianza=0.81")
    pregunta = peticiones[0]["questions"]["calidad"]
    assert pregunta["type"] == "score" and len(pregunta["criteria"]) == 5
    assert peticiones[0]["temperature"] == 1.0
    assert peticiones[0]["state"]["esperado"] == "Está enviado"


def test_el_comando_evaluar_escribe_el_reporte(agente, tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    casos = cargar(GOLDEN)
    args = argparse.Namespace(golden=GOLDEN, juez="ninguno", modelo_juez="x")
    juez = SimpleNamespace(calificar=lambda p, r, e: Calificacion(5, True))
    assert ejecutar_evaluacion(args, agente(modelo_ideal(casos)), juez) == 0
    assert "| Juez (1-5) | 5.00 |" in (tmp_path / "reportes" / "evaluacion.md").read_text()
    filas = (tmp_path / "reportes" / "resultados.jsonl").read_text().splitlines()
    assert json.loads(filas[0])["id"] == "estado-enviado"
    assert "ALERTA" not in capsys.readouterr().out
