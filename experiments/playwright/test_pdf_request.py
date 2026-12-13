
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    request = p.request.new_context()

    url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"

    respuesta = request.get(url)

    print("Estado HTTP:", respuesta.status)
    print("Tipo de contenido:", respuesta.headers.get("content-type"))

    if respuesta.ok and respuesta.body().startswith(b"%PDF-"):
        archivo = Path("experiments/playwright/downloads/comprobante_http.pdf")
        archivo.write_bytes(respuesta.body())

        print("PDF recuperado correctamente")
    else:
        print("No se pudo recuperar un PDF valido")

    request.dispose()
