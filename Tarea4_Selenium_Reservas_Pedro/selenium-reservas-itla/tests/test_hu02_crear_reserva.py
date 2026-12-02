"""HU-02: Registrar una reserva de laboratorio."""
from tests.pages import AgendaPage, ReservaForm
from tests.utils import fecha


def test_hu02_crear_camino_feliz(sesion, base_url):
    ReservaForm(sesion, base_url).nueva().llenar(
        "María Santos", "Redes", fecha(5), 10, 2, 12, proyector=True).guardar()
    ag = AgendaPage(sesion, base_url)
    assert "Reserva creada con éxito" in ag.texto("mensaje")
    assert "María Santos" in ag.col("solicitante")
    assert "10:00 - 12:00" in ag.col("horario")
    assert ag.col("proyector").count("Sí") == 2


def test_hu02_crear_negativo_conflicto_y_fecha_pasada(sesion, base_url):
    f = ReservaForm(sesion, base_url).nueva()
    # Se traslapa con la reserva de Redes de mañana 09:00-11:00
    f.llenar("Pedro Ruiz", "Redes", fecha(1), 10, 1, 5).guardar()
    assert "Conflicto: el laboratorio ya está reservado" in f.errores()
    f.llenar("Pedro Ruiz", "Redes", fecha(-1), 10, 1, 5).guardar()
    assert "No se pueden reservar fechas pasadas" in f.errores()
    f.llenar("Ab", "Redes", fecha(10), 10, 1, 5).guardar()
    assert "entre 3 y 40 caracteres" in f.errores()


def test_hu02_crear_limites_capacidad_horario_y_anticipacion(sesion, base_url):
    f = ReservaForm(sesion, base_url).nueva()
    # Extremos válidos: hoy, última franja 20:00-22:00, capacidad máxima de Robótica (12)
    f.llenar("Carla Díaz", "Robótica", fecha(0), 20, 2, 12).guardar()
    assert "Reserva creada con éxito" in AgendaPage(sesion, base_url).texto("mensaje")
    # Anticipación máxima válida: 90 días, y personas mínimas: 1
    f.nueva().llenar("Carla Díaz", "Robótica", fecha(90), 8, 1, 1).guardar()
    assert "Reserva creada con éxito" in AgendaPage(sesion, base_url).texto("mensaje")
    # Justo fuera de los límites
    f.nueva().llenar("Carla Díaz", "Robótica", fecha(30), 8, 1, 13).guardar()
    assert "entre 1 y 12 para Robótica" in f.errores()
    f.llenar("Carla Díaz", "Robótica", fecha(30), 20, 3, 5).guardar()
    assert "terminar a más tardar a las 22:00" in f.errores()
    f.llenar("Carla Díaz", "Robótica", fecha(91), 8, 1, 5).guardar()
    assert "máximo 90 días" in f.errores()
