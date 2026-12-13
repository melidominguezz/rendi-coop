
from pathlib import Path
from playwright.sync_api import sync_playwright
import time

perfil = Path("experiments/playwright/browser_profile")

with sync_playwright() as p:
    contexto = p.chromium.launch_persistent_context(
        user_data_dir=str(perfil),
        headless=False
    )

    cookies = contexto.cookies()

    if any(c["name"] == "rendicoop_prueba" for c in cookies):
        print("Cookie recuperada correctamente")
    else:
        contexto.add_cookies([{
            "name": "rendicoop_prueba",
            "value": "sesion_activa",
            "url": "https://example.com",
            "expires": time.time() + 86400
        }])

        print("Cookie creada correctamente")

    contexto.close()
