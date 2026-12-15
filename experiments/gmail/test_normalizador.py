
from normalizador import normalizar_importe

importes = [
    "ARS 12,500.00",
    "ARS 8,750.50",
    "ARS 950.00",
    "USD 15.25",
    "ARS 0.00"
]

for importe in importes:

    resultado = normalizar_importe(importe)

    print("Original:", importe)
    print("Moneda:", resultado["moneda"])
    print("Importe:", resultado["importe"])
    print("Tipo:", type(resultado["importe"]))
    print("-" * 40)
