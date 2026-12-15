
from decimal import Decimal
from datetime import datetime


def normalizar_importe(importe):

    moneda, valor = importe.strip().split(maxsplit=1)

    valor = valor.replace(",", "")

    return {
        "moneda": moneda,
        "importe": Decimal(valor)
    }

def normalizar_fecha(fecha):

    return datetime.strptime(fecha.strip(), "%d/%m/%Y").date()


def normalizar_hora(hora):

    hora = hora.strip().lower()
    hora = hora.replace("a.m.", "AM")
    hora = hora.replace("p.m.", "PM")

    return datetime.strptime(hora, "%I:%M %p").time()