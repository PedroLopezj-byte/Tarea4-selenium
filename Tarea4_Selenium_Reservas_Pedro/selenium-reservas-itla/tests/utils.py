from datetime import date, timedelta


def fecha(dias=0):
    """Fecha ISO relativa a hoy (las reglas de negocio dependen de la fecha actual)."""
    return (date.today() + timedelta(days=dias)).isoformat()
