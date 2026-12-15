
from decimal import Decimal


def normalizar_importe(importe):

    moneda, valor = importe.strip().split(maxsplit=1)

    valor = valor.replace(",", "")

    return {
        "moneda": moneda,
        "importe": Decimal(valor)
    }
