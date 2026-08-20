def calcular_metricas(*numeros, **opciones):
    if not numeros:
        return None

    operacion = opciones.get("operacion", "suma")

    if operacion == "promedio":
        resultado = sum(numeros) / len(numeros)
    elif operacion == "suma":
        resultado = sum(numeros)
    else:
        raise ValueError(f"Operación no soportada: {operacion}")

    redondear = opciones.get("redondear", False)
    if redondear:
        decimales = redondear if isinstance(redondear, int) and redondear is not True else 2
        resultado = round(resultado, decimales)

    return resultado


if __name__ == "__main__":
    print(calcular_metricas(4, 8, 15, 16, 23, 42, operacion="promedio"))
    print(calcular_metricas(4, 8, 15, 16, 23, 42, operacion="promedio", redondear=2))
    print(calcular_metricas(1, 2, 3, operacion="suma"))
    print(calcular_metricas(1, 3, 5, operacion="promedio", redondear=3))
