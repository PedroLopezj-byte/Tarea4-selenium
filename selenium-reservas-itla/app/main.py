"""Sistema de Reservas de Laboratorios (Login + CRUD de reservas).
Proyecto individual - Tarea 4 Selenium - ITLA.
"""
from datetime import date, timedelta
from functools import wraps

from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "itla-reservas-selenium"

USUARIO = "coordinador"
CLAVE = "Lab#2026"
CRED_MAX = 20

LABS = {"Redes": 20, "Electrónica": 15, "Software": 30, "Robótica": 12}  # capacidad
HORA_INICIO_MIN, HORA_FIN_MAX = 8, 22
DURACIONES = [1, 2, 3, 4]
MAX_DIAS = 90
SOLICITANTE_MIN, SOLICITANTE_MAX = 3, 40
MOTIVO_MIN, MOTIVO_MAX = 5, 100

reservas = {}
cancelaciones = []
_next_id = 1


def reset_datos():
    global _next_id
    reservas.clear()
    cancelaciones.clear()
    _next_id = 1
    hoy = date.today()
    agregar(dict(solicitante="Ana Pérez", lab="Redes", fecha=hoy + timedelta(days=1),
                 hora=9, duracion=2, personas=10, proyector=False))
    agregar(dict(solicitante="Luis Gómez", lab="Software", fecha=hoy + timedelta(days=2),
                 hora=14, duracion=1, personas=25, proyector=True))


def agregar(d):
    global _next_id
    reservas[_next_id] = {"id": _next_id, **d}
    _next_id += 1


def validar(form, excluir_id=None):
    errores = []
    sol = (form.get("solicitante") or "").strip()
    if not (SOLICITANTE_MIN <= len(sol) <= SOLICITANTE_MAX):
        errores.append(f"El nombre del solicitante debe tener entre {SOLICITANTE_MIN} y {SOLICITANTE_MAX} caracteres.")
    lab = form.get("lab")
    if lab not in LABS:
        errores.append("Seleccione un laboratorio válido.")
    f = None
    try:
        f = date.fromisoformat(form.get("fecha", ""))
        if f < date.today():
            errores.append("No se pueden reservar fechas pasadas.")
        elif f > date.today() + timedelta(days=MAX_DIAS):
            errores.append(f"Solo se puede reservar con máximo {MAX_DIAS} días de anticipación.")
    except ValueError:
        errores.append("La fecha no es válida.")
    try:
        hora = int(form.get("hora"))
        dur = int(form.get("duracion"))
        if dur not in DURACIONES or hora < HORA_INICIO_MIN:
            raise ValueError
        if hora + dur > HORA_FIN_MAX:
            errores.append(f"La reserva debe terminar a más tardar a las {HORA_FIN_MAX}:00.")
    except (TypeError, ValueError):
        errores.append("Seleccione una hora y una duración válidas.")
        hora = dur = None
    personas = None
    try:
        personas = int(form.get("personas"))
        cap = LABS.get(lab)
        if cap and not (1 <= personas <= cap):
            errores.append(f"El número de personas debe estar entre 1 y {cap} para {lab}.")
        elif not cap and personas < 1:
            errores.append("El número de personas debe ser al menos 1.")
    except (TypeError, ValueError):
        errores.append("El número de personas debe ser un entero.")
    if not errores:
        for r in reservas.values():
            if r["id"] != excluir_id and r["lab"] == lab and r["fecha"] == f \
                    and hora < r["hora"] + r["duracion"] and r["hora"] < hora + dur:
                errores.append("Conflicto: el laboratorio ya está reservado en ese horario.")
                break
    datos = dict(solicitante=sol, lab=lab, fecha=f, hora=hora, duracion=dur,
                 personas=personas, proyector=form.get("proyector") == "on")
    return datos, errores


def requiere_login(fn):
    @wraps(fn)
    def w(*a, **k):
        if not session.get("user"):
            return redirect(url_for("login"))
        return fn(*a, **k)
    return w


@app.template_filter("slug")
def slug(nombre):
    import unicodedata
    n = unicodedata.normalize("NFD", nombre)
    return "".join(c for c in n if unicodedata.category(c) != "Mn").lower()


@app.context_processor
def inyectar():
    return {"LABS": LABS}


@app.template_filter("hhmm")
def hhmm(h):
    return f"{int(h):02d}:00"


@app.route("/")
def inicio():
    return redirect(url_for("agenda") if session.get("user") else url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        u, c = request.form.get("usuario", ""), request.form.get("clave", "")
        if not u or not c:
            error = "Ingrese usuario y clave."
        elif len(u) > CRED_MAX or len(c) > CRED_MAX:
            error = f"Usuario y clave admiten máximo {CRED_MAX} caracteres."
        elif u == USUARIO and c == CLAVE:
            session["user"] = u
            return redirect(url_for("agenda"))
        else:
            error = "Credenciales incorrectas."
    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/reservas")
@requiere_login
def agenda():
    lab = request.args.get("lab", "")
    solo_proy = request.args.get("proyector") == "on"
    lista = [r for r in reservas.values()
             if (not lab or r["lab"] == lab) and (not solo_proy or r["proyector"])]
    lista.sort(key=lambda r: (r["fecha"], r["hora"]))
    return render_template("agenda.html", reservas=lista, labs=LABS, lab=lab,
                           solo_proy=solo_proy, cancelaciones=cancelaciones)


def _form(titulo, errores, datos):
    return render_template("form.html", titulo=titulo, errores=errores, d=datos, labs=LABS,
                           duraciones=DURACIONES, horas=range(HORA_INICIO_MIN, HORA_FIN_MAX))


@app.route("/reservas/nueva", methods=["GET", "POST"])
@requiere_login
def nueva():
    if request.method == "POST":
        datos, errores = validar(request.form)
        if errores:
            return _form("Nueva reserva", errores, request.form)
        agregar(datos)
        flash("Reserva creada con éxito.")
        return redirect(url_for("agenda"))
    return _form("Nueva reserva", [], {"duracion": "1", "hora": "8"})


@app.route("/reservas/<int:rid>/editar", methods=["GET", "POST"])
@requiere_login
def editar(rid):
    r = reservas.get(rid)
    if not r:
        return redirect(url_for("agenda"))
    if request.method == "POST":
        datos, errores = validar(request.form, excluir_id=rid)
        if errores:
            return _form("Modificar reserva", errores, request.form)
        r.update(datos)
        flash("Reserva modificada con éxito.")
        return redirect(url_for("agenda"))
    d = {**r, "fecha": r["fecha"].isoformat(), "hora": str(r["hora"]), "duracion": str(r["duracion"]),
         "proyector": "on" if r["proyector"] else ""}
    return _form("Modificar reserva", [], d)


@app.route("/reservas/<int:rid>/cancelar", methods=["GET", "POST"])
@requiere_login
def cancelar(rid):
    r = reservas.get(rid)
    if not r:
        return redirect(url_for("agenda"))
    error = None
    if request.method == "POST":
        motivo = (request.form.get("motivo") or "").strip()
        if not (MOTIVO_MIN <= len(motivo) <= MOTIVO_MAX):
            error = f"El motivo es obligatorio ({MOTIVO_MIN} a {MOTIVO_MAX} caracteres)."
        else:
            del reservas[rid]
            cancelaciones.append({"id": rid, "solicitante": r["solicitante"], "lab": r["lab"], "motivo": motivo})
            flash("Reserva cancelada correctamente.")
            return redirect(url_for("agenda"))
    return render_template("cancelar.html", r=r, error=error, motivo=request.form.get("motivo", ""))


reset_datos()

if __name__ == "__main__":
    app.run(port=5000)
