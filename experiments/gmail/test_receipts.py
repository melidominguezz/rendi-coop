
from gmail_auth import conectar_gmail

servicio = conectar_gmail()

resultado = servicio.users().messages().list(
    userId="me",
    q='from:noreply@uber.com subject:"Tu viaje"',
    maxResults=50
).execute()

mensajes = resultado.get("messages", [])
cantidad = 0

for mensaje in mensajes:

    detalle = servicio.users().messages().get(
        userId="me",
        id=mensaje["id"],
        format="metadata",
        metadataHeaders=["From", "Subject", "Date"]
    ).execute()

    encabezados = {
        h["name"].lower(): h["value"]
        for h in detalle["payload"]["headers"]
    }

    remitente = encabezados.get("from", "")
    asunto = encabezados.get("subject", "")

    if "Recibos de Uber" in remitente and asunto.startswith("Tu viaje"):
        cantidad += 1

        print("ID:", mensaje["id"])
        print("Asunto:", asunto)
        print("Fecha del correo:", encabezados.get("date"))
        print("-" * 50)

print("Total de recibos encontrados:", cantidad)
