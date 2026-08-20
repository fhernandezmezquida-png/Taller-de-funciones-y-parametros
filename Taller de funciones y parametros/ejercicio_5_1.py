def procesar_coleccion(lista_datos, funcion_transformacion, funcion_filtro):
    return [funcion_transformacion(x) for x in lista_datos if funcion_filtro(x)]


if __name__ == "__main__":
    numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    es_par = lambda n: n % 2 == 0
    duplicar = lambda n: n * 2

    print(procesar_coleccion(numeros, duplicar, es_par))

    def es_mayor_a_5(n):
        return n > 5

    def elevar_al_cuadrado(n):
        return n ** 2

    print(procesar_coleccion(numeros, elevar_al_cuadrado, es_mayor_a_5))
