
from gmail_auth import conectar_gmail

servicio = conectar_gmail()

resultado = servicio.users().messages().list(
    userId="me",
    q="from:(uber.com)",
    maxResults=20
).execute()

mensajes = resultado.get("messages", [])

for mensaje in mensajes:

    detalle = servicio.users().messages().get(
        userId="me",
        id=mensaje["id"],
        format="metadata",
        metadataHeaders=["From", "Subject", "Date"]
    ).execute()

    encabezados = {
        h["name"]: h["value"]
        for h in detalle["payload"]["headers"]
    }

    print("Remitente:", encabezados.get("From"))
    print("Asunto:", encabezados.get("Subject"))
    print("Fecha:", encabezados.get("Date"))
    print("-" * 50)
