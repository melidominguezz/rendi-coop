
from gmail_auth import conectar_gmail

servicio = conectar_gmail()

resultado = servicio.users().messages().list(
    userId="me",
    q="from:(uber.com)",
    maxResults=10
).execute()

mensajes = resultado.get("messages", [])

print("Correos encontrados:", len(mensajes))

for mensaje in mensajes:
    print("ID:", mensaje["id"])
