def buscar_clave_profunda(estructura, clave_objetivo):
    if isinstance(estructura, dict):
        if clave_objetivo in estructura:
            return estructura[clave_objetivo]
        for valor in estructura.values():
            resultado = buscar_clave_profunda(valor, clave_objetivo)
            if resultado is not None:
                return resultado
    elif isinstance(estructura, list):
        for item in estructura:
            resultado = buscar_clave_profunda(item, clave_objetivo)
            if resultado is not None:
                return resultado
    return None


if __name__ == "__main__":
    data = {
        "usuario": {
            "perfil": {
                "contacto": {"email": "fabian@solvitech.co"}
            }
        },
        "config": {"tema": "oscuro"},
        "historial": [
            {"accion": "login"},
            {"accion": "logout", "detalle": {"ip": "192.168.1.10"}},
        ],
    }

    print(buscar_clave_profunda(data, "email"))    
    print(buscar_clave_profunda(data, "ip"))        
    print(buscar_clave_profunda(data, "no_existe")) 
