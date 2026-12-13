
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.set_content("""
        <h1>Prueba RendiCoop</h1>
        <button id="recibo"
                onclick="this.innerText='Recibo encontrado'">
            Ver recibo
        </button>
    """)

    boton = page.locator("#recibo")
    boton.click()

    print(boton.inner_text())

    input("Presioná Enter para cerrar el navegador")

    browser.close()
