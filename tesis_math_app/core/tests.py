"""
Pruebas automatizadas del núcleo numérico.

Se ejecutan con:  python manage.py test
Verifican la malla, la velocidad del frente frente a la solución teórica
y la concordancia entre los métodos de Crank-Nicolson y diferencias finitas.
"""
import contextlib
import io

import numpy as np
from django.test import SimpleTestCase

from core.df_simulador import ejecutar_simulacion_df
from core.simulador import ejecutar_simulacion

# Caso de referencia (Tabla 3 del documento; Castrillón et al., 2022)
PARAMS = {
    'phi': 0.25, 'k1': 2e-11, 'k2': 1e-11, 'Tmax': 5000, 'dt': 1.0,
    'Sw_inj': 0.372, 'Sw_ini': 0.72, 'Sw_star': 0.37,
    'window_size': 12, 'paso_animacion': 100,
}
L = 0.10          # longitud del medio [m]
DX = 0.5e-3       # tamaño de celda esperado [m]


def correr(funcion):
    with contextlib.redirect_stdout(io.StringIO()):  # oculta los print del solucionador
        return funcion(dict(PARAMS))


def velocidad_regimen(res, capa, t_ini=2000, t_fin=4900):
    """Pendiente de la posición del frente en régimen permanente (ajuste lineal)."""
    t = np.array(res['tiempos'])
    pos = np.array(res[f'posiciones_sw{capa}'])
    m = (t >= t_ini) & (t <= t_fin)
    return np.polyfit(t[m], pos[m], 1)[0]


class NucleoNumericoTests(SimpleTestCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.res = {
            'Crank-Nicolson': correr(ejecutar_simulacion),
            'Diferencias finitas': correr(ejecutar_simulacion_df),
        }

    def test_malla_uniforme_con_el_mismo_dx_del_calculo(self):
        """Los nodos donde se ubica el frente deben estar separados el mismo dx del cálculo."""
        for metodo, res in self.res.items():
            with self.subTest(metodo=metodo):
                x = np.array(res['x'])
                self.assertAlmostEqual(x[0], 0.0)
                self.assertAlmostEqual(x[-1], L)
                np.testing.assert_allclose(np.diff(x), DX, rtol=1e-9)

    def test_velocidad_del_frente_igual_a_la_teorica(self):
        """En régimen permanente, la velocidad de cada capa difiere < 0,2 % de la teórica."""
        for metodo, res in self.res.items():
            v_teo = res['velocidad_teorica_global']
            for capa in (1, 2):
                with self.subTest(metodo=metodo, capa=capa):
                    v = velocidad_regimen(res, capa)
                    self.assertLess(abs(v / v_teo - 1), 0.002)

    def test_error_de_posicion_no_crece_en_regimen_permanente(self):
        """El error frente a la solución teórica se mantiene acotado (< 4 mm) y estable."""
        for metodo, res in self.res.items():
            t = np.array(res['tiempos'])
            m = t >= 2000
            for capa in (1, 2):
                with self.subTest(metodo=metodo, capa=capa):
                    err = np.array(res[f'error_sw{capa}'])[m]
                    self.assertLess(err.max(), 4e-3)
                    self.assertLess(err.max() - err.min(), 0.5e-3)

    def test_ambos_metodos_coinciden(self):
        """Crank-Nicolson y diferencias finitas dan la misma posición del frente (< 0,1 mm)."""
        cn, df = self.res['Crank-Nicolson'], self.res['Diferencias finitas']
        n = min(len(cn['posiciones_sw1']), len(df['posiciones_sw1']))
        for capa in (1, 2):
            with self.subTest(capa=capa):
                a = np.array(cn[f'posiciones_sw{capa}'][:n])
                b = np.array(df[f'posiciones_sw{capa}'][:n])
                self.assertLess(np.abs(a - b).max(), 1e-4)

    def test_saturacion_dentro_de_limites_fisicos(self):
        """La saturación final queda entre la de inyección y la inicial (sin oscilaciones)."""
        for metodo, res in self.res.items():
            for capa in (1, 2):
                with self.subTest(metodo=metodo, capa=capa):
                    sw = np.array(res[f'Sw{capa}'])
                    self.assertGreaterEqual(sw.min(), PARAMS['Sw_inj'] - 1e-3)
                    self.assertLessEqual(sw.max(), PARAMS['Sw_ini'] + 1e-3)
