def generar_reporte(titulo, *secciones, **firmas):
    print(f"REPORTE: {titulo}")
    for s in secciones:
        print(f"  - Sección: {s}")
    for k, v in firmas.items():
        print(f"  * Firma [{k}]: {v}")


if __name__ == "__main__":
    secciones_basicas = ("Introducción", "Resumen Ejecutivo")   # tupla
    secciones_extra = ["Anexos", "Conclusiones"]                # lista
    firmas = {"autor": "Fabián", "revisor": "Comité Académico"}  # dict

    generar_reporte("Informe Trimestral", *secciones_basicas, *secciones_extra, **firmas)
