
from uber_parser import extraer_datos


def generar_recibo(fecha):

    return f"""
    <div data-testid="header_date">{fecha}</div>
    <div data-testid="total_fare_amount">ARS 1500.00</div>
    <div data-testid="address_point_0_address">Origen de prueba</div>
    <div data-testid="address_point_1_address">Destino de prueba</div>
    <div data-testid="address_point_0_time">8:30 a.m.</div>
    <div data-testid="address_point_1_time">8:45 a.m.</div>
    """


recibos = [
    generar_recibo("01/12/2026"),
    generar_recibo("31/02/2026"),
    generar_recibo("03/12/2026")
]

for numero, recibo in enumerate(recibos, start=1):

    print(f"Recibo {numero}")

    try:
        viaje = extraer_datos(recibo)
        print("Procesado correctamente:", viaje["fecha"])

    except ValueError as error:
        print("Error detectado:", error)

    print("-" * 40)

print("Procesamiento finalizado.")
