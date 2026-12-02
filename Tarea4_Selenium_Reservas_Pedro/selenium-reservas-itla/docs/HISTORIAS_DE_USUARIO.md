# Historias de Usuario - Sistema de Reservas de Laboratorios

Copiar/importar al tablero de Jira o Azure DevOps (ver `docs/GUIA_ENTREGA.md`).

## HU-01 Acceso del coordinador
**Como coordinador de laboratorios quiero iniciar sesión para gestionar las reservas de forma segura.**

**Criterios de aceptación**
- Con usuario coordinador y clave válida se accede a la agenda y se muestra el usuario activo.
- Al cerrar sesión se regresa a la pantalla de acceso.

**Criterios de rechazo**
- Credenciales incorrectas muestran 'Credenciales incorrectas' y no se accede.
- Campos vacíos muestran 'Ingrese usuario y clave'.
- Usuario o clave de más de 20 caracteres son rechazados; 20 caracteres es el máximo permitido.
- Sin sesión, ninguna ruta de reservas es accesible (redirige al acceso).

**Pruebas automatizadas:** `tests/test_hu01_acceso.py` (camino feliz, negativa, límites)

## HU-02 Registrar reserva de laboratorio
**Como coordinador quiero registrar una reserva indicando laboratorio, fecha, hora, duración y personas para asegurar el uso del espacio.**

**Criterios de aceptación**
- Con datos válidos se muestra 'Reserva creada con éxito' y aparece en la agenda con su horario.
- Se aceptan los extremos: fecha de hoy y a 90 días, franja 20:00-22:00, 1 persona y la capacidad máxima del laboratorio (Robótica = 12).

**Criterios de rechazo**
- Si el laboratorio ya está reservado en un horario que se traslapa, se rechaza por conflicto.
- No se permiten fechas pasadas ni a más de 90 días.
- La reserva no puede terminar después de las 22:00.
- Personas fuera de 1 a capacidad del laboratorio; solicitante fuera de 3 a 40 caracteres.

**Pruebas automatizadas:** `tests/test_hu02_crear_reserva.py` (camino feliz, negativa, límites)

## HU-03 Consultar y filtrar la agenda
**Como coordinador quiero ver la agenda y filtrarla por laboratorio y proyector para ubicar reservas rápidamente.**

**Criterios de aceptación**
- La agenda muestra las reservas ordenadas por fecha y hora con su horario de inicio y fin.
- Los filtros por laboratorio y 'solo con proyector' se pueden combinar y limpiar.

**Criterios de rechazo**
- Un filtro sin coincidencias muestra 'No hay reservas para mostrar'.
- Filtrar por un laboratorio con reservas pero sin proyector no devuelve resultados.

**Pruebas automatizadas:** `tests/test_hu03_consultar_agenda.py` (camino feliz, negativa, límites)

## HU-04 Modificar una reserva
**Como coordinador quiero modificar una reserva para ajustar horario, laboratorio o asistentes.**

**Criterios de aceptación**
- Con datos válidos se muestra 'Reserva modificada con éxito' y la agenda refleja los cambios.
- Una reserva puede ampliar su propio horario sin generar conflicto consigo misma.

**Criterios de rechazo**
- Mover la reserva a un horario ocupado por otra reserva se rechaza por conflicto y no se altera el dato original.
- Cambiar a un laboratorio cuya capacidad es menor que el número de personas se rechaza (13 > 12); 12 es aceptado.

**Pruebas automatizadas:** `tests/test_hu04_modificar_reserva.py` (camino feliz, negativa, límites)

## HU-05 Cancelar una reserva con motivo
**Como coordinador quiero cancelar una reserva indicando el motivo para liberar el laboratorio y dejar registro.**

**Criterios de aceptación**
- Con un motivo válido se muestra 'Reserva cancelada correctamente', la reserva sale de la agenda y queda en el historial de cancelaciones.
- Se pueden cancelar todas las reservas hasta dejar la agenda vacía.

**Criterios de rechazo**
- Sin motivo la cancelación se rechaza y la reserva permanece.
- Motivo de menos de 5 o más de 100 caracteres se rechaza; 5 y 100 son aceptados.

**Pruebas automatizadas:** `tests/test_hu05_cancelar_reserva.py` (camino feliz, negativa, límites)
