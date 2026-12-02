"""HU-05: Cancelar una reserva indicando el motivo (la reserva se elimina de la agenda)."""
from tests.pages import AgendaPage, CancelarPage


def test_hu05_cancelar_camino_feliz(sesion, base_url):
    CancelarPage(sesion, base_url).abrir(1).confirmar("Cambio de planificación del curso")
    ag = AgendaPage(sesion, base_url)
    assert "Reserva cancelada correctamente" in ag.texto("mensaje")
    assert "Ana Pérez" not in ag.col("solicitante")
    assert any("Cambio de planificación" in h for h in ag.historial())


def test_hu05_cancelar_negativo_sin_motivo(sesion, base_url):
    c = CancelarPage(sesion, base_url).abrir(1).confirmar("")
    assert "El motivo es obligatorio" in c.texto("error-motivo")
    assert "Ana Pérez" in AgendaPage(sesion, base_url).abrir().col("solicitante")


def test_hu05_cancelar_limites_longitud_del_motivo(sesion, base_url):
    c = CancelarPage(sesion, base_url).abrir(1)
    c.confirmar("abcd")                                  # 4 < mínimo 5
    assert "5 a 100 caracteres" in c.texto("error-motivo")
    c.confirmar("a" * 101)                               # 101 > máximo 100
    assert "5 a 100 caracteres" in c.texto("error-motivo")
    c.confirmar("a" * 100)                               # máximo válido
    ag = AgendaPage(sesion, base_url)
    assert "Reserva cancelada correctamente" in ag.texto("mensaje")
    CancelarPage(sesion, base_url).abrir(2).confirmar("12345")   # mínimo válido
    assert AgendaPage(sesion, base_url).abrir().existe("sin-resultados")   # agenda vacía
