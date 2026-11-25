
import os


class Terminal:

    # Colores ANSI

    RESET = "\033[0m"
    NEGRITA = "\033[1m"

    ROJO = "\033[91m"
    VERDE = "\033[92m"
    AMARILLO = "\033[93m"
    AZUL = "\033[94m"
    MAGENTA = "\033[95m"
    CIAN = "\033[96m"
    BLANCO = "\033[97m"

    ANCHO = 60

    @staticmethod
    def limpiar():
        os.system("cls" if os.name == "nt" else "clear")

    @classmethod
    def linea(cls, caracter="=", color=None):

        if color is None:
            color = cls.CIAN

        print(
            f"{color}"
            f"{caracter * cls.ANCHO}"
            f"{cls.RESET}"
        )

    @classmethod
    def encabezado(cls, titulo, subtitulo=""):

        print()

        cls.linea()

        print(
            f"{cls.NEGRITA}{cls.CIAN}"
            f"{titulo.center(cls.ANCHO)}"
            f"{cls.RESET}"
        )

        if subtitulo:

            print(
                f"{cls.AMARILLO}"
                f"{subtitulo.center(cls.ANCHO)}"
                f"{cls.RESET}"
            )

        cls.linea()

    @classmethod
    def opcion(cls, numero, descripcion):

        color = cls.ROJO if str(numero) == "0" else cls.VERDE

        print(
            f"{color}[{numero}]{cls.RESET} "
            f"{descripcion}"
        )

    @classmethod
    def exito(cls, mensaje):

        print(
            f"\n{cls.VERDE}[OK] "
            f"{mensaje}{cls.RESET}"
        )

    @classmethod
    def error(cls, mensaje):

        print(
            f"\n{cls.ROJO}[ERROR] "
            f"{mensaje}{cls.RESET}"
        )

    @classmethod
    def advertencia(cls, mensaje):

        print(
            f"\n{cls.AMARILLO}[AVISO] "
            f"{mensaje}{cls.RESET}"
        )

    @classmethod
    def informacion(cls, mensaje):

        print(
            f"\n{cls.CIAN}[INFO] "
            f"{mensaje}{cls.RESET}"
        )

    @classmethod
    def solicitar(cls, mensaje):

        return input(
            f"\n{cls.AMARILLO}"
            f"{mensaje}{cls.RESET}"
        ).strip()

    @classmethod
    def pausa(cls):

        input(
            f"\n{cls.CIAN}"
            "Presione Enter para continuar..."
            f"{cls.RESET}"
        )

    @classmethod
    def tabla(cls, encabezados, filas):

        encabezados = [str(e) for e in encabezados]

        filas = [
            [str(valor) for valor in fila]
            for fila in filas
        ]

        anchos = [
            max(
                [len(encabezado)] +
                [len(fila[i]) for fila in filas]
            )
            for i, encabezado in enumerate(encabezados)
        ]

        separador = "+" + "+".join(
            "-" * (ancho + 2)
            for ancho in anchos
        ) + "+"

        def formatear(fila):

            return "| " + " | ".join(
                valor.ljust(ancho)
                for valor, ancho in zip(fila, anchos)
            ) + " |"

        print(f"{cls.CIAN}{separador}{cls.RESET}")

        print(
            f"{cls.NEGRITA}"
            f"{formatear(encabezados)}"
            f"{cls.RESET}"
        )

        print(f"{cls.CIAN}{separador}{cls.RESET}")

        for fila in filas:
            print(formatear(fila))

        print(f"{cls.CIAN}{separador}{cls.RESET}")
