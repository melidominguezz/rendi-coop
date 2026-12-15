
import unittest

from decimal import Decimal
from datetime import date, time

from normalizador import (
    normalizar_importe,
    normalizar_fecha,
    normalizar_hora
)


class TestNormalizador(unittest.TestCase):

    def test_importe_ars(self):
        resultado = normalizar_importe("ARS 12,500.00")

        self.assertEqual(resultado["moneda"], "ARS")
        self.assertEqual(resultado["importe"], Decimal("12500.00"))

    def test_importe_usd(self):
        resultado = normalizar_importe("USD 15.25")

        self.assertEqual(resultado["moneda"], "USD")
        self.assertEqual(resultado["importe"], Decimal("15.25"))

    def test_importe_cero(self):
        resultado = normalizar_importe("ARS 0.00")

        self.assertEqual(resultado["importe"], Decimal("0.00"))

    def test_importes_invalidos(self):
        for valor in [None, "", "ARS abc", "ARS -1500.00"]:

            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    normalizar_importe(valor)

    def test_fecha(self):
        self.assertEqual(
            normalizar_fecha("20/11/2026"),
            date(2026, 11, 20)
        )

    def test_fecha_bisiesta(self):
        self.assertEqual(
            normalizar_fecha("29/02/2024"),
            date(2024, 2, 29)
        )

    def test_fechas_invalidas(self):
        for valor in [None, "", "31/02/2026"]:

            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    normalizar_fecha(valor)

    def test_hora_manana(self):
        self.assertEqual(
            normalizar_hora("5:52 a.m."),
            time(5, 52)
        )

    def test_hora_tarde(self):
        self.assertEqual(
            normalizar_hora("4:19 p.m."),
            time(16, 19)
        )

    def test_medianoche(self):
        self.assertEqual(
            normalizar_hora("12:00 a.m."),
            time(0, 0)
        )

    def test_mediodia(self):
        self.assertEqual(
            normalizar_hora("12:00 p.m."),
            time(12, 0)
        )

    def test_horarios_invalidos(self):
        for valor in [None, "", "25:30 p.m."]:

            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    normalizar_hora(valor)


if __name__ == "__main__":
    unittest.main(verbosity=2)
