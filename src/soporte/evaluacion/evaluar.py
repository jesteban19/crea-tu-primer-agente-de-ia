"""Corre el agente sobre el conjunto dorado y mide calidad, tools, latencia y costo."""

import statistics
import time
from dataclasses import dataclass

from agent_framework import Agent
from azure.ai.evaluation import F1ScoreEvaluator

from .costo import TARIFA_EJEMPLO, Tarifa, costo_usd, tokens
from .dataset import Caso
from .juez import Juez


def tools_llamadas(respuesta) -> list[str]:
    return [c.name for m in respuesta.messages for c in m.contents if c.type == "function_call"]


@dataclass
class Resumen:
    casos: int
    f1_promedio: float
    aprobados: float  # fracción de casos con F1 ≥ umbral
    acierto_tools: float
    latencia_p95_ms: float
    costo_total_usd: float
    tokens_totales: int
    juez_promedio: float | None = None


async def evaluar(
    agente: Agent,
    casos: list[Caso],
    tarifa: Tarifa = TARIFA_EJEMPLO,
    juez: Juez | None = None,
) -> tuple[list[dict], Resumen]:
    f1 = F1ScoreEvaluator(threshold=0.5)  # métrica determinista: no necesita un modelo juez
    filas: list[dict] = []
    for caso in casos:
        inicio = time.perf_counter()
        respuesta = await agente.run(caso.pregunta)  # sin sesión: cada caso es independiente
        latencia = (time.perf_counter() - inicio) * 1000
        puntaje = f1(response=respuesta.text, ground_truth=caso.esperado)
        usadas = tools_llamadas(respuesta)
        entrada, salida = tokens(respuesta)
        fila = {
            "id": caso.id,
            "respuesta": respuesta.text,
            "f1": round(puntaje["f1_score"], 3),
            "aprobado": puntaje["f1_score_result"] == "pass",
            "tool_ok": (caso.tool_esperada in usadas) if caso.tool_esperada else not usadas,
            "latencia_ms": round(latencia, 1),
            "tokens": entrada + salida,
            "costo_usd": costo_usd(respuesta, tarifa),
        }
        if juez:
            fila["juez"] = juez.calificar(caso.pregunta, respuesta.text, caso.esperado).puntaje
        filas.append(fila)
    return filas, resumir(filas)


def resumir(filas: list[dict]) -> Resumen:
    n = len(filas)
    latencias = sorted(f["latencia_ms"] for f in filas)
    p95 = latencias[min(n - 1, round(0.95 * (n - 1)))] if n else 0.0
    jueces = [f["juez"] for f in filas if "juez" in f]
    return Resumen(
        casos=n,
        f1_promedio=round(statistics.fmean(f["f1"] for f in filas), 3) if n else 0.0,
        aprobados=sum(f["aprobado"] for f in filas) / n if n else 0.0,
        acierto_tools=sum(f["tool_ok"] for f in filas) / n if n else 0.0,
        latencia_p95_ms=p95,
        costo_total_usd=round(sum(f["costo_usd"] for f in filas), 6),
        tokens_totales=sum(f["tokens"] for f in filas),
        juez_promedio=round(statistics.fmean(jueces), 2) if jueces else None,
    )
