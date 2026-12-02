"""HU-03: Consultar y filtrar la agenda de reservas."""
from tests.pages import AgendaPage


def test_hu03_agenda_camino_feliz_ordenada(sesion, base_url):
    ag = AgendaPage(sesion, base_url).abrir()
    assert ag.col("solicitante") == ["Ana Pérez", "Luis Gómez"]   # orden por fecha
    assert ag.col("horario") == ["09:00 - 11:00", "14:00 - 15:00"]


def test_hu03_agenda_negativa_filtro_sin_coincidencias(sesion, base_url):
    ag = AgendaPage(sesion, base_url).abrir().filtrar(lab="Robótica")
    assert "No hay reservas para mostrar" in ag.texto("sin-resultados")
    ag.filtrar(lab="Redes", solo_proyector=True)       # Redes existe, pero sin proyector
    assert ag.existe("sin-resultados")


def test_hu03_agenda_limites_combinacion_y_limpiar(sesion, base_url):
    ag = AgendaPage(sesion, base_url).abrir().filtrar(solo_proyector=True)
    assert ag.col("solicitante") == ["Luis Gómez"]
    ag.filtrar(lab="Software", solo_proyector=True)    # un único resultado exacto
    assert ag.col("lab") == ["Software"]
    ag.limpiar()
    assert len(ag.col("solicitante")) == 2             # sin filtros vuelve todo
