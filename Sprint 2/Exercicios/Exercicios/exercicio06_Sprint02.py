def my_map(lista1, potencia):

    lista2 = map(potencia, lista1)
    lista_list = list(lista2)

    return lista_list

lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

nova_lista = my_map(lista, lambda lista : lista ** 2)

print(nova_lista)