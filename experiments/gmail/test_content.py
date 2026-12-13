from uber_parser import extraer_datos 
from gmail_auth import conectar_gmail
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

        viaje = extraer_datos(html)

        for campo, valor in viaje.items():
            print(f"{campo}: {valor}")

    for subparte in parte.get("parts", []):
        leer_contenido(subparte)

for mensaje in resultado.get("messages", []):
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
