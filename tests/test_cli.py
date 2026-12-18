from soporte.cli import main, saludo
from soporte.config import nombre_tienda


def test_saludo_incluye_la_tienda():
    assert saludo("Tienda Pixel").startswith("Hola, soy el asistente de soporte de Tienda Pixel")


def test_lee_el_nombre_desde_el_entorno(monkeypatch, capsys):
    monkeypatch.setenv("TIENDA_NOMBRE", "Retro Store")
    assert nombre_tienda() == "Retro Store"
    assert main() == 0
    assert "Retro Store" in capsys.readouterr().out
