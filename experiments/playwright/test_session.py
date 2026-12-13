
from pathlib import Path
from playwright.sync_api import sync_playwright

perfil = Path("experiments/playwright/browser_profile")

with sync_playwright() as p:
    contexto = p.chromium.launch_persistent_context(
        user_data_dir=str(perfil),
        headless=False
    )

    page = contexto.pages[0]

    page.goto("https://www.google.com")

    print("Perfil persistente iniciado")

    input("Presiona Enter para cerrar el navegador")

    contexto.close()
