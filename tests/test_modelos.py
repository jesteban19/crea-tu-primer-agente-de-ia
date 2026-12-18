import pytest
from pydantic import ValidationError

from soporte.dominio.modelos import EstadoPedido, Pedido

BASE = {
    "id": "A1001",
    "cliente": "ana@correo.com",
    "fecha": "2026-11-20",
    "lineas": [{"producto": "Control", "cantidad": 2, "precio": 25.0}],
}


def test_convierte_y_calcula_el_total():
    pedido = Pedido.model_validate(BASE | {"estado": "enviado"})
    assert pedido.estado is EstadoPedido.ENVIADO
    assert pedido.fecha.year == 2026
    assert pedido.total == 50.0


@pytest.mark.parametrize(
    "cambio",
    [{"id": "B1"}, {"cliente": "sin-arroba"}, {"lineas": []}, {"estado": "perdido"}],
)
def test_rechaza_datos_invalidos(cambio):
    with pytest.raises(ValidationError):
        Pedido.model_validate(BASE | cambio)
