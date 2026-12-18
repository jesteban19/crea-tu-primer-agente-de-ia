"""Puerta de evaluación: con el modelo real, el agente debe pasar todos los umbrales.

Se ejecuta a mano (o en CI con workflow_dispatch) antes de desplegar:
    SOPORTE_EVAL_REAL=1 uv run pytest -m evaluacion_real --no-cov
"""

import os
from pathlib import Path

import pytest

from soporte.config import cargar_config
from soporte.contenedor import construir
from soporte.evaluacion.alertas import revisar
from soporte.evaluacion.dataset import cargar
from soporte.evaluacion.evaluar import evaluar

RAIZ = Path(__file__).parents[1]

pytestmark = [
    pytest.mark.evaluacion_real,
    pytest.mark.skipif(
        os.environ.get("SOPORTE_EVAL_REAL") != "1",
        reason="usa el modelo real (SOPORTE_EVAL_REAL=1)",
    ),
]


async def test_el_agente_real_pasa_la_puerta(tmp_path):
    app = construir(
        RAIZ / "datos" / "pedidos.json",
        cargar_config(),
        conocimiento=RAIZ / "conocimiento",
        memoria=tmp_path,
    )
    _, resumen = await evaluar(app.agente, cargar(RAIZ / "evals" / "golden.jsonl"))
    assert revisar(resumen) == [], resumen
