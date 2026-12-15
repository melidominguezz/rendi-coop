
def formatear_fecha(fecha):
    return fecha.strftime("%d/%m/%Y")


def formatear_importe(importe):

    if importe == importe.to_integral_value():
        return format(importe, ".0f")

    return format(importe, ".2f")


def formatear_direccion(direccion):

    if not direccion:
        return None

    return direccion.split(",")[0].strip()


def formatear_hora(hora):
    return hora.strftime("%H:%M")


def formatear_viaje(viaje):

    return {
        "fecha": formatear_fecha(viaje["fecha"]),
        "importe": formatear_importe(viaje["importe"]),
        "origen": formatear_direccion(viaje["origen"]),
        "destino": formatear_direccion(viaje["destino"]),
        "hora_salida": formatear_hora(viaje["hora_salida"]),
        "hora_llegada": formatear_hora(viaje["hora_llegada"]),
        "moneda": viaje["moneda"]
    }
