
import unittest

from decimal import Decimal
from datetime import date, time

from uber_parser import extraer_datos


class TestUberParser(unittest.TestCase):

    def generar_recibo(
        self,
        fecha="04/12/2026",
        importe="ARS 1500.00",
        hora_salida="8:30 a.m.",
        hora_llegada="8:45 a.m."
    ):

        return f"""
        <div data-testid="header_date">{fecha}</div>
        <div data-testid="total_fare_amount">{importe}</div>
        <div data-testid="address_point_0_address">Origen de prueba</div>
        <div data-testid="address_point_1_address">Destino de prueba</div>
        <div data-testid="address_point_0_time">{hora_salida}</div>
        <div data-testid="address_point_1_time">{hora_llegada}</div>
        """

    def test_recibo_valido(self):

        viaje = extraer_datos(self.generar_recibo())

        esperado = {
            "fecha": date(2026, 12, 4),
            "importe": Decimal("1500.00"),
            "moneda": "ARS",
            "origen": "Origen de prueba",
            "destino": "Destino de prueba",
            "hora_salida": time(8, 30),
            "hora_llegada": time(8, 45)
        }

        self.assertEqual(viaje, esperado)

    def test_fecha_invalida(self):

        html = self.generar_recibo(fecha="31/02/2026")

        with self.assertRaises(ValueError):
            extraer_datos(html)

    def test_importe_invalido(self):

        html = self.generar_recibo(importe="ARS abc")

        with self.assertRaises(ValueError):
            extraer_datos(html)

    def test_horario_invalido(self):

        html = self.generar_recibo(hora_salida="25:30 a.m.")

        with self.assertRaises(ValueError):
            extraer_datos(html)

    def test_recibo_vacio(self):

        with self.assertRaises(ValueError):
            extraer_datos("")


if __name__ == "__main__":
    unittest.main(verbosity=2)
