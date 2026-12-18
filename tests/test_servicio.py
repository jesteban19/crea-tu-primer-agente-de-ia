import asyncio
import time
from datetime import date
from pathlib import Path

import pytest

from soporte.errores import PedidoNoEncontrado
from soporte.notificaciones import avisar_a_todos
from soporte.repositorio import RepositorioJson
from soporte.servicio import ServicioPedidos

DATOS = Path(__file__).parents[1] / "datos" / "pedidos.json"


@pytest.fixture
def servicio() -> ServicioPedidos:
    return ServicioPedidos(RepositorioJson(DATOS))


def test_buscar_y_errores(servicio):
    assert servicio.buscar(" a1001 ").total == 50.0
    with pytest.raises(PedidoNoEncontrado):
        servicio.buscar("A0000")


def test_pedidos_de_un_cliente_del_mas_nuevo_al_mas_viejo(servicio):
    assert [p.id for p in servicio.de_cliente("ANA@correo.com")] == ["A1003", "A1001"]


def test_politica_de_devolucion(servicio):
    hoy = date(2026, 12, 16)
    assert servicio.puede_devolverse(servicio.buscar("A1001"), hoy) is True  # 26 días
    assert servicio.puede_devolverse(servicio.buscar("A1004"), hoy) is False  # más de 30
    assert servicio.puede_devolverse(servicio.buscar("A1002"), hoy) is False  # no entregado


def test_resumen(servicio):
    assert servicio.resumen() == {"pendiente": 1, "enviado": 1, "entregado": 2, "cancelado": 0}


async def test_los_avisos_salen_en_paralelo(servicio):
    async def lento(pedido):
        await asyncio.sleep(0.2)
        return pedido.id

    inicio = time.perf_counter()
    assert await avisar_a_todos(servicio.repo.listar(), lento) == [
        "A1001",
        "A1002",
        "A1003",
        "A1004",
    ]
    assert time.perf_counter() - inicio < 0.5  # en serie tardaría 0,8 s
