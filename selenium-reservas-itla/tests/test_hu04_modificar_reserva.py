"""HU-04: Modificar una reserva existente."""
from tests.pages import AgendaPage, ReservaForm
from tests.utils import fecha


def test_hu04_modificar_camino_feliz(sesion, base_url):
    ReservaForm(sesion, base_url).editar(1).llenar(
        "Ana Pérez", "Redes", fecha(1), 14, 2, 20, proyector=True).guardar()
    ag = AgendaPage(sesion, base_url)
    assert "Reserva modificada con éxito" in ag.texto("mensaje")
    assert "14:00 - 16:00" in ag.col("horario")
    assert "20" in ag.col("personas")                  # capacidad máxima de Redes


def test_hu04_modificar_negativo_conflicto_con_otra_reserva(sesion, base_url):
    f = ReservaForm(sesion, base_url).editar(1)
    # Mover a Software, pasado mañana 14:00 -> choca con la reserva #2
    f.llenar("Ana Pérez", "Software", fecha(2), 14, 1, 10).guardar()
    assert "Conflicto: el laboratorio ya está reservado" in f.errores()
    assert "Redes" in AgendaPage(sesion, base_url).abrir().col("lab")   # no cambió


def test_hu04_modificar_limites_sin_chocar_consigo_misma_y_capacidad(sesion, base_url):
    f = ReservaForm(sesion, base_url).editar(1)
    # Ampliar su propio horario (09-12) no debe contar como conflicto consigo misma
    f.llenar("Ana Pérez", "Redes", fecha(1), 9, 3, 10).guardar()
    assert "09:00 - 12:00" in AgendaPage(sesion, base_url).col("horario")
    f.editar(1).llenar("Ana Pérez", "Robótica", fecha(1), 9, 3, 13).guardar()
    assert "entre 1 y 12 para Robótica" in f.errores()       # 13 > capacidad
    f.llenar("Ana Pérez", "Robótica", fecha(1), 9, 3, 12).guardar()   # 12 = límite
    assert "Reserva modificada con éxito" in AgendaPage(sesion, base_url).texto("mensaje")
