def separaLista(lista1):

    tamanho = len(lista1)
    tamanho_div = tamanho//3

    lista2 = []
    lista3 = []
    lista4 = []

    for n in range(tamanho_div):
        lista2.append(lista1[n])

    for n in range(tamanho_div):
        del lista1[0]

    for n in range(tamanho_div):
        lista3.append(lista1[n])

    for n in range(tamanho_div):
        del lista1[0]

    for n in range(tamanho_div):
        lista4.append(lista1[n])
    
    return lista2, lista3, lista4

lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

novaLista1, novaLista2, novaLista3 = separaLista(lista)

print(novaLista1, novaLista2, novaLista3)