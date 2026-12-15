
from normalizador import normalizar_importe

from normalizador import normalizar_fecha

from normalizador import normalizar_hora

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


fechas = [
    "20/11/2026",
    "04/12/2026",
    "01/01/2027",
    "29/02/2024"
]

print("PRUEBAS DE NORMALIZACIÓN DE FECHAS")

for fecha in fechas:

    resultado = normalizar_fecha(fecha)

    print("Original:", fecha)
    print("Normalizada:", resultado)
    print("Tipo:", type(resultado))
    print("-" * 40)


horarios = [
    "5:52 a.m.",
    "4:19 p.m.",
    "12:00 a.m.",
    "12:00 p.m.",
    "11:59 p.m.",
    "1:05 a.m."
]

print("PRUEBAS DE NORMALIZACIÓN DE HORARIOS")

for hora in horarios:

    resultado = normalizar_hora(hora)

    print("Original:", hora)
    print("Normalizado:", resultado)
    print("Tipo:", type(resultado))
    print("-" * 40)