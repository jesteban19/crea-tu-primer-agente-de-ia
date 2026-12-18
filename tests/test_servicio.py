import asyncio
import logging
import time
from datetime import date

import pytest

from soporte.aplicacion.avisos import avisar_a_todos
from soporte.dominio.errores import PedidoNoEncontradoError


def test_buscar_y_errores(servicio, caplog):
    assert servicio.buscar(" a1001 ").total == 50.0
    with caplog.at_level(logging.INFO), pytest.raises(PedidoNoEncontradoError):
        servicio.buscar("A0000")
    assert "Pedido no encontrado: A0000" in caplog.text


def test_pedidos_de_un_cliente_del_mas_nuevo_al_mas_viejo(servicio):
    assert [p.id for p in servicio.de_cliente("ANA@correo.com")] == ["A1003", "A1001"]


@pytest.mark.parametrize(
    ("pedido_id", "esperado"),
    [("A1001", True), ("A1004", False), ("A1002", False)],
    ids=["entregado-hace-26-dias", "entregado-hace-mas-de-30", "aun-no-entregado"],
)
def test_politica_de_devolucion(servicio, pedido_id, esperado):
    hoy = date(2026, 12, 16)
    assert servicio.puede_devolverse(servicio.buscar(pedido_id), hoy) is esperado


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
