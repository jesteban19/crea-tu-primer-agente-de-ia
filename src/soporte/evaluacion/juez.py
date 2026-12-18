"""Jueces: un modelo califica cada respuesta del 1 al 5.

Tres opciones, de la más simple a la más experimental:
- JuezEvaluacionAzure: RelevanceEvaluator de azure-ai-evaluation con cualquier modelo
  compatible con OpenAI (Azure OpenAI o Foundry Local).
- JuezDecision: un modelo de decisión de Foundry Local responde una pregunta de tipo
  "score" con un puntaje y su confianza. TODO: verificar (API en preview, sin docs en Learn).
"""

from dataclasses import dataclass
from typing import Any, Protocol


@dataclass(frozen=True)
class Calificacion:
    puntaje: float  # 1 (mala) a 5 (excelente)
    aprobado: bool
    detalle: str = ""


class Juez(Protocol):
    def calificar(self, pregunta: str, respuesta: str, esperado: str) -> Calificacion: ...


class JuezEvaluacionAzure:
    """Envuelve RelevanceEvaluator. Recibe la configuración del modelo juez."""

    def __init__(self, config: Any, umbral: int = 3, evaluador: Any = None) -> None:
        if evaluador is None:
            from azure.ai.evaluation import RelevanceEvaluator

            evaluador = RelevanceEvaluator(config, threshold=umbral)
        self.evaluador = evaluador

    def calificar(self, pregunta: str, respuesta: str, esperado: str) -> Calificacion:
        r = self.evaluador(query=pregunta, response=respuesta)
        return Calificacion(
            puntaje=float(r["relevance"]),
            aprobado=r.get("relevance_result") == "pass",
            detalle=str(r.get("relevance_reason", "")),
        )


CRITERIOS = [
    "1: no responde la pregunta o inventa datos",
    "2: responde poco y con errores importantes",
    "3: responde en parte; falta información clave",
    "4: correcta, con detalles menores por mejorar",
    "5: correcta, completa y coincide con la respuesta esperada",
]


class JuezDecision:
    """Juez con un modelo de decisión de Foundry Local (Decision API, preview).

    `sesion` es un DecisionSession abierto (o un doble de prueba con `decide`).
    """

    def __init__(self, sesion: Any, umbral: float = 3, crear_peticion: Any = None) -> None:
        if crear_peticion is None:
            from foundry_local_sdk import DecisionRequest

            crear_peticion = DecisionRequest
        self.sesion = sesion
        self.umbral = umbral
        self.crear_peticion = crear_peticion

    def peticion(self, pregunta: str, respuesta: str, esperado: str) -> dict[str, Any]:
        return {
            # state: los datos que el modelo debe juzgar.
            "state": {"pregunta": pregunta, "respuesta": respuesta, "esperado": esperado},
            # questions: preguntas tipadas; aquí una de tipo "score" con criterios.
            "questions": {
                "calidad": {
                    "type": "score",
                    "criteria": CRITERIOS,
                    "instructions": "¿Qué tan bien responde 'respuesta' comparada con 'esperado'?",
                }
            },
            "temperature": 1.0,  # la Decision API exige temperatura 1.0
        }

    def calificar(self, pregunta: str, respuesta: str, esperado: str) -> Calificacion:
        resultado = self.sesion.decide(
            self.crear_peticion(**self.peticion(pregunta, respuesta, esperado))
        )
        respuesta_juez = resultado["answers"]["calidad"]
        puntaje = float(respuesta_juez["score"])
        confianza = float(respuesta_juez.get("confidence", 0))
        return Calificacion(puntaje, puntaje >= self.umbral, f"confianza={confianza:.2f}")
