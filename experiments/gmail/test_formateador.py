
import unittest

from datetime import date, time
from decimal import Decimal

from formateador import (
    formatear_fecha,
    formatear_importe,
    formatear_direccion,
    formatear_hora,
    formatear_viaje
)


class TestFormateador(unittest.TestCase):

    def test_fecha_argentina(self):
        self.assertEqual(
            formatear_fecha(date(2026, 12, 4)),
            "04/12/2026"
        )

    def test_importe_entero(self):
        self.assertEqual(
            formatear_importe(Decimal("1500.00")),
            "1500"
        )

    def test_importe_decimal(self):
        self.assertEqual(
            formatear_importe(Decimal("1500.50")),
            "1500.50"
        )

    def test_direccion_completa(self):
        self.assertEqual(
            formatear_direccion(
                "Av. Corrientes 1500, C1042, CABA, Argentina"
            ),
            "Av. Corrientes 1500"
        )

    def test_direccion_simple(self):
        self.assertEqual(
            formatear_direccion("Av. Corrientes 1500"),
            "Av. Corrientes 1500"
        )

    def test_direccion_ausente(self):
        self.assertIsNone(formatear_direccion(None))

    def test_hora(self):
        self.assertEqual(
            formatear_hora(time(16, 19)),
            "16:19"
        )

    def test_viaje_completo(self):

        viaje = {
            "fecha": date(2026, 12, 4),
            "importe": Decimal("1500.00"),
            "moneda": "ARS",
            "origen": "Av. Corrientes 1500, CABA, Argentina",
            "destino": "Av. Santa Fe 2000, CABA, Argentina",
            "hora_salida": time(8, 30),
            "hora_llegada": time(8, 45)
        }

        esperado = {
            "fecha": "04/12/2026",
            "importe": "1500",
            "moneda": "ARS",
            "origen": "Av. Corrientes 1500",
            "destino": "Av. Santa Fe 2000",
            "hora_salida": "08:30",
            "hora_llegada": "08:45"
        }

        self.assertEqual(formatear_viaje(viaje), esperado)


if __name__ == "__main__":
    unittest.main(verbosity=2)
