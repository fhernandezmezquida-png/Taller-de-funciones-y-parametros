from collections import OrderedDict


def crear_perfil_usuario(nombre, email, rol):
    if "@" not in email:
        return f"Error: el email '{email}' no es válido, falta el símbolo '@'."
    return OrderedDict([
        ("nombre", nombre),
        ("email", email),
        ("rol", rol),
    ])


if __name__ == "__main__":
    
    print(crear_perfil_usuario("Laura Gómez", "laura@empresa.com", "Desarrolladora"))

    print(crear_perfil_usuario(rol="Admin", nombre="Carlos", email="carlos_sin_arroba"))
