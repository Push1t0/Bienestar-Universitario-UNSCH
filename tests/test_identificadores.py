
import unittest

from modelos.estudiante import Estudiante
from modelos.profesional import Profesional
from modelos.administrador import Administrador


class TestIdentificadores(unittest.TestCase):

    def crear_estudiante(self, identificador):

        return Estudiante(
            identificador,
            "Juan",
            "Pérez",
            "juan@unsch.edu.pe",
            "20260001",
            "Ingeniería de Sistemas"
        )

    def crear_profesional(self, identificador):

        return Profesional(
            identificador,
            "María",
            "García",
            "maria@unsch.edu.pe",
            "Psicología",
            "PRO001"
        )

    def crear_administrador(self, identificador):

        return Administrador(
            identificador,
            "Carlos",
            "López",
            "carlos@unsch.edu.pe",
            "Administrador"
        )

    def test_id_estudiante_correcto(self):

        estudiante = self.crear_estudiante("E001")

        self.assertEqual(estudiante.id_usuario, "E001")

    def test_id_profesional_correcto(self):

        profesional = self.crear_profesional("P001")

        self.assertEqual(profesional.id_usuario, "P001")

    def test_id_administrador_correcto(self):

        administrador = self.crear_administrador("A001")

        self.assertEqual(administrador.id_usuario, "A001")

    def test_id_estudiante_incorrecto(self):

        with self.assertRaises(ValueError):
            self.crear_estudiante("P001")

    def test_id_profesional_incorrecto(self):

        with self.assertRaises(ValueError):
            self.crear_profesional("A001")

    def test_id_administrador_incorrecto(self):

        with self.assertRaises(ValueError):
            self.crear_administrador("E001")

    def test_id_formato_antiguo(self):

        with self.assertRaises(ValueError):
            self.crear_estudiante("U001")

    def test_id_sin_numeros(self):

        with self.assertRaises(ValueError):
            self.crear_estudiante("EABC")

    def test_id_incompleto(self):

        with self.assertRaises(ValueError):
            self.crear_estudiante("E01")

    def test_id_vacio(self):

        with self.assertRaises(ValueError):
            self.crear_estudiante("")

    def test_id_no_texto(self):

        with self.assertRaises(ValueError):
            self.crear_estudiante(1001)

    def test_id_numeracion_extendida(self):

        estudiante = self.crear_estudiante("E1000")

        self.assertEqual(estudiante.id_usuario, "E1000")


if __name__ == "__main__":
    unittest.main()
