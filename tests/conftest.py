"""Fixtures compartidas por todos los tests."""

from pathlib import Path

import pytest

from soporte.repositorio import RepositorioJson
from soporte.servicio import ServicioPedidos

RAIZ = Path(__file__).parents[1]


@pytest.fixture
def datos() -> Path:
    return RAIZ / "datos" / "pedidos.json"


@pytest.fixture
def servicio(datos) -> ServicioPedidos:
    return ServicioPedidos(RepositorioJson(datos))
