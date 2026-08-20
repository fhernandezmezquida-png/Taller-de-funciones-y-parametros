def ejecutar_mision(nombre_tarea, al_exito=None, al_error=None):
    try:
        if "fallo" in nombre_tarea.lower():
            raise RuntimeError("Recurso no disponible")

        resultado = f"'{nombre_tarea}' completada correctamente"
        if al_exito:
            al_exito(nombre_tarea, resultado)

    except Exception as e:
        if al_error:
            al_error(nombre_tarea, str(e))


if __name__ == "__main__":
    def on_exito(tarea, resultado):
        print(f"  [OK] {tarea}: {resultado}")

    def on_error(tarea, error):
        print(f"  [FALLÓ] {tarea}: {error}")

    ejecutar_mision("Backup nocturno", al_exito=on_exito, al_error=on_error)
    ejecutar_mision("Sincronizar-fallo", al_exito=on_exito, al_error=on_error)
    ejecutar_mision("Sin hooks registrados")
