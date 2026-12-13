
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

CARPETA = Path(__file__).resolve().parent

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send"
]

def conectar_gmail():
    credenciales = None
    token = CARPETA / "token.json"

    if token.exists():
        credenciales = Credentials.from_authorized_user_file(
            str(token), SCOPES
        )

    if not credenciales or not credenciales.valid:
        if credenciales and credenciales.expired and credenciales.refresh_token:
            credenciales.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CARPETA / "credentials.json"),
                SCOPES
            )
            credenciales = flow.run_local_server(port=0)

        token.write_text(
            credenciales.to_json(),
            encoding="utf-8"
        )

    return build("gmail", "v1", credentials=credenciales)
