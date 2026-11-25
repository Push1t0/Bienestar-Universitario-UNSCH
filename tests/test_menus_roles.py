
import unittest

from unittest.mock import MagicMock, patch

from interfaces.menu_profesional import MenuProfesional
from interfaces.menu_administrador import MenuAdministrador


class TestMenuProfesional(unittest.TestCase):

    def setUp(self):

        self.profesional = MagicMock()
        self.servicios = MagicMock()
        self.citas = MagicMock()
        self.autenticacion = MagicMock()

        with patch(
            "interfaces.menu_profesional.MenuCuenta"
        ) as clase_cuenta:

            self.cuenta = clase_cuenta.return_value

            self.menu = MenuProfesional(
                self.profesional,
                self.servicios,
                self.citas,
                self.autenticacion
            )

    def test_opciones_profesional(self):

        opciones = {
            "1": "consultar_agenda",
            "2": "consultar_citas",
            "3": "registrar_atencion",
            "4": "registrar_inasistencia"
        }

        for opcion, metodo in opciones.items():

            with self.subTest(opcion=opcion):

                with (
                    patch(
                        "interfaces.menu_profesional.Terminal"
                    ) as terminal,
                    patch.object(
                        self.menu, metodo
                    ) as accion
                ):

                    terminal.solicitar.side_effect = [
                        opcion, "0"
                    ]

                    self.menu.ejecutar()

                    accion.assert_called_once()

    def test_cambiar_contrasena(self):

        with patch(
            "interfaces.menu_profesional.Terminal"
        ) as terminal:

            terminal.solicitar.side_effect = [
                "5", "0"
            ]

            self.menu.ejecutar()

            self.cuenta.cambiar_contrasena.assert_called_once()

    def test_opcion_invalida(self):

        with patch(
            "interfaces.menu_profesional.Terminal"
        ) as terminal:

            terminal.solicitar.side_effect = [
                "99", "0"
            ]

            self.menu.ejecutar()

            terminal.error.assert_called_once()

    def test_cerrar_sesion(self):

        with patch(
            "interfaces.menu_profesional.Terminal"
        ) as terminal:

            terminal.solicitar.return_value = "0"

            self.menu.ejecutar()

            terminal.exito.assert_called_once()
            terminal.solicitar.assert_called_once()


class TestMenuAdministrador(unittest.TestCase):

    def setUp(self):

        self.administrador = MagicMock()
        self.usuarios = MagicMock()
        self.servicios = MagicMock()
        self.citas = MagicMock()
        self.autenticacion = MagicMock()

        with patch(
            "interfaces.menu_administrador.MenuCuenta"
        ) as clase_cuenta:

            self.cuenta = clase_cuenta.return_value

            self.menu = MenuAdministrador(
                self.administrador,
                self.usuarios,
                self.servicios,
                self.citas,
                self.autenticacion
            )

    def test_opciones_administrador(self):

        opciones = {
            "1": "registrar_estudiante",
            "2": "registrar_profesional",
            "3": "registrar_servicio",
            "4": "gestionar_horarios",
            "7": "gestionar_credenciales"
        }

        for opcion, metodo in opciones.items():

            with self.subTest(opcion=opcion):

                with (
                    patch(
                        "interfaces.menu_administrador.Terminal"
                    ) as terminal,
                    patch.object(
                        self.menu, metodo
                    ) as accion
                ):

                    terminal.solicitar.side_effect = [
                        opcion, "0"
                    ]

                    self.menu.ejecutar()

                    accion.assert_called_once()

    def test_consultar_citas_y_reportes(self):

        with patch(
            "interfaces.menu_administrador.Terminal"
        ) as terminal:

            terminal.solicitar.side_effect = [
                "5", "6", "0"
            ]

            self.menu.ejecutar()

            self.citas.mostrar_citas.assert_called_once()

            self.administrador.generar_reporte.assert_called_once_with(
                self.citas.citas
            )

    def test_cambiar_contrasena(self):

        with patch(
            "interfaces.menu_administrador.Terminal"
        ) as terminal:

            terminal.solicitar.side_effect = [
                "8", "0"
            ]

            self.menu.ejecutar()

            self.cuenta.cambiar_contrasena.assert_called_once()

    def test_submenu_horarios(self):

        opciones = {
            "1": "asignar_profesional",
            "2": "registrar_horario",
            "3": "consultar_agenda"
        }

        for opcion, metodo in opciones.items():

            with self.subTest(opcion=opcion):

                with (
                    patch(
                        "builtins.input",
                        side_effect=[opcion, "0"]
                    ),
                    patch("builtins.print"),
                    patch.object(
                        self.menu, metodo
                    ) as accion
                ):

                    self.menu.gestionar_horarios()

                    accion.assert_called_once()


if __name__ == "__main__":
    unittest.main()
