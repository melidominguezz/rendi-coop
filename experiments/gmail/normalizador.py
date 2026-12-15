
from decimal import Decimal, InvalidOperation
from datetime import datetime


def normalizar_importe(importe):

    if not isinstance(importe, str) or not importe.strip():
        raise ValueError("Importe ausente o inválido")

    try:
        moneda, valor = importe.strip().split(maxsplit=1)

        valor = Decimal(valor.replace(",", ""))

        if not valor.is_finite() or valor < 0:
            raise ValueError()

        return {
            "moneda": moneda,
            "importe": valor
        }

    except (ValueError, InvalidOperation):
        raise ValueError("Formato de importe inválido") from None


def normalizar_fecha(fecha):

    if not isinstance(fecha, str) or not fecha.strip():
        raise ValueError("Fecha ausente o inválida")

    try:
        return datetime.strptime(fecha.strip(), "%d/%m/%Y").date()

    except ValueError:
        raise ValueError("Formato de fecha inválido") from None


def normalizar_hora(hora):

    if not isinstance(hora, str) or not hora.strip():
        raise ValueError("Horario ausente o inválido")

    hora = hora.strip().lower()
    hora = hora.replace("a.m.", "AM")
    hora = hora.replace("p.m.", "PM")

    try:
        return datetime.strptime(hora, "%I:%M %p").time()

    except ValueError:
        raise ValueError("Formato de horario inválido") from None
