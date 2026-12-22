import unittest
from referencia import candidatos, leer

class PruebasReferencia(unittest.TestCase):
    def setUp(self):
        self.p = leer("procesos.csv")
        self.n = leer("red.csv")

    def test_resultado_completo(self):
        self.assertEqual(candidatos(self.p, self.n), ["N1", "N2", "N3"])

    def test_pid_reutilizado(self):
        self.assertEqual(candidatos(self.p, [self.n[0], self.n[1]]), ["N1", "N2"])

    def test_dispositivo_distinto(self):
        self.assertEqual(candidatos(self.p, [self.n[8]]), [])

    def test_id_vacio_o_ausente(self):
        self.assertEqual(candidatos(self.p, self.n[4:6]), [])

    def test_tipo_puerto_y_proceso(self):
        self.assertEqual(candidatos(self.p, [self.n[3], self.n[6], self.n[7]]), [])

    def test_evento_anterior_al_proceso(self):
        self.assertEqual(candidatos(self.p, [self.n[9]]), [])

    def test_sin_telemetria_de_procesos(self):
        self.assertEqual(candidatos([], self.n), [])

if __name__ == "__main__":
    unittest.main()
