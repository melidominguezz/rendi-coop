
from pathlib import Path
from playwright.sync_api import sync_playwright
import base64

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page(accept_downloads=True)

    # Generar un PDF de prueba
    page.set_content("<h1>Comprobante de prueba RendiCoop</h1>")
    pdf = page.pdf()

    # Codificar el PDF para crear un enlace de descarga
    contenido = base64.b64encode(pdf).decode("ascii")

    page.set_content(f"""
        <h1>Prueba de descarga RendiCoop</h1>
        <a href="data:application/pdf;base64,{contenido}"
           download="comprobante_prueba.pdf">
            Descargar PDF
        </a>
    """)

    with page.expect_download() as download_info:
        page.get_by_text("Descargar PDF").click()

    download = download_info.value

    carpeta = Path("experiments/playwright/downloads")
    carpeta.mkdir(parents=True, exist_ok=True)

    download.save_as(carpeta / "comprobante_prueba.pdf")

    print("PDF descargado correctamente")

    input("Presiona Enter para cerrar el navegador")

    browser.close()
