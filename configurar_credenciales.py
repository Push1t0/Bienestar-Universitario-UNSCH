
from gestores.gestor_autenticacion import GestorAutenticacion


def main():

    autenticacion = GestorAutenticacion()
  
    credenciales = {
        "E001": "Estudiante123",
        "E002": "Estudiante123",
        "P001": "Profesional123",
        "P002": "Profesional123",
        "P003": "Profesional123",
        "A001": "Admin12345"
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
