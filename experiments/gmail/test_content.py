
from uber_parser import extraer_datos
from gmail_auth import conectar_gmail
from formateador import formatear_viaje
import base64


servicio = conectar_gmail()

resultado = servicio.users().messages().list(
    userId="me",
    q='from:noreply@uber.com subject:"Tu viaje"',
    maxResults=10
).execute()



def leer_contenido(parte):

    tipo = parte.get("mimeType", "")
    datos = parte.get("body", {}).get("data")

    if datos and tipo == "text/html":

        contenido = base64.urlsafe_b64decode(datos)
        html = contenido.decode("utf-8", errors="replace")

        try:
            viaje = extraer_datos(html)
            viaje_formateado = formatear_viaje(viaje)

            for campo, valor in viaje_formateado.items():
                print(f"{campo}: {valor}")

        except ValueError as error:
            print(f"No se pudo procesar el recibo: {error}")

    for subparte in parte.get("parts", []):
        leer_contenido(subparte)



mensajes = resultado.get("messages", [])

print("Correos encontrados:", len(mensajes))

for mensaje in mensajes:

    detalle = servicio.users().messages().get(
        userId="me",
        id=mensaje["id"],
        format="full"
    ).execute()

    encabezados = {
        h["name"].lower(): h["value"]
        for h in detalle["payload"]["headers"]
    }

    if (
        "Recibos de Uber" in encabezados.get("from", "")
        and encabezados.get("subject", "").startswith("Tu viaje")
    ):

        print("Asunto:", encabezados["subject"])

        leer_contenido(detalle["payload"])

        print("-" * 50)

print("Procesamiento finalizado.")
