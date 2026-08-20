def aplanar_lista(lista_anidada):
    resultado = []
    for elemento in lista_anidada:
        if isinstance(elemento, list):
            resultado.extend(aplanar_lista(elemento))  
        else:
            resultado.append(elemento)
    return resultado


if __name__ == "__main__":
    print(aplanar_lista([1, [2, [3, 4], 5], 6, [7]]))

    print(aplanar_lista([1, [2, [3, [4, [5, [6]]]]]]))

    print(aplanar_lista([])) 
