from gmail_auth import conectar_gmail

servicio = conectar_gmail()

perfil = servicio.users().getProfile(userId="me").execute()

print("Conexion exitosa con Gmail")
print("Cuenta conectada:", perfil["emailAddress"])