
from gestores.gestor_autenticacion import GestorAutenticacion


def main():

    autenticacion = GestorAutenticacion()

    credenciales = {
        "U001": "Estudiante123",
        "U004": "Estudiante123",
        "U002": "Profesional123",
        "U005": "Profesional123",
        "U006": "Profesional123",
        "U003": "Admin12345"
    }

    for id_usuario, contrasena in credenciales.items():

        if not autenticacion.tiene_credenciales(id_usuario):

            autenticacion.registrar_credenciales(
                id_usuario,
                contrasena
            )

            print(f"Credenciales creadas: {id_usuario}")

        else:
            print(f"El usuario {id_usuario} ya tiene credenciales.")

    print("\nConfiguración finalizada.")


if __name__ == "__main__":
    main()
