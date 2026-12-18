from pathlib import Path

from soporte.cli import main, saludo
from soporte.config import nombre_tienda

DATOS = Path(__file__).parents[1] / "datos" / "pedidos.json"


def test_saludo_incluye_la_tienda():
    assert saludo("Tienda Pixel").startswith("Hola, soy el asistente de soporte de Tienda Pixel")


def test_lee_el_nombre_desde_el_entorno(monkeypatch, capsys):
    monkeypatch.setenv("TIENDA_NOMBRE", "Retro Store")
    assert nombre_tienda() == "Retro Store"
    assert main([], DATOS) == 0
    assert "Retro Store" in capsys.readouterr().out


def test_comandos_de_pedidos(capsys):
    assert main(["pedido", "a1002"], DATOS) == 0
    assert "A1002 · enviado · 135.50 USD" in capsys.readouterr().out
    assert main(["pedido", "A9999"], DATOS) == 1
    assert "No existe el pedido A9999" in capsys.readouterr().out
    assert main(["avisar"], DATOS) == 0
    assert "beto@correo.com" in capsys.readouterr().out
