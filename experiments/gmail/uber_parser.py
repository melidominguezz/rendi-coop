
from bs4 import BeautifulSoup
from normalizador import normalizar_importe, normalizar_fecha
from normalizador import normalizar_importe, normalizar_fecha, normalizar_hora


def extraer_datos(html):

    soup = BeautifulSoup(html, "html.parser")

    def obtener_texto(identificador):
        elemento = soup.find(
            attrs={"data-testid": identificador}
        )

        return elemento.get_text(strip=True) if elemento else None

    datos = {
        "fecha": obtener_texto("header_date"),
        "importe": obtener_texto("total_fare_amount"),
        "origen": obtener_texto("address_point_0_address"),
        "destino": obtener_texto("address_point_1_address"),
        "hora_salida": obtener_texto("address_point_0_time"),
        "hora_llegada": obtener_texto("address_point_1_time"),
        "vehiculo": obtener_texto("vehicle_type"),
        "distancia_duracion": obtener_texto("distance_duration")
    }

    importe_normalizado = normalizar_importe(datos["importe"])

    datos["importe"] = importe_normalizado["importe"]
    datos["moneda"] = importe_normalizado["moneda"]

    datos["fecha"] = normalizar_fecha(datos["fecha"])


    datos["hora_salida"] = normalizar_hora(datos["hora_salida"])
    datos["hora_llegada"] = normalizar_hora(datos["hora_llegada"])

    return datos
